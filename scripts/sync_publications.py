#!/usr/bin/env python3
"""Collect the publications that cite or mention KIParla from OpenAlex.

    python scripts/sync_publications.py

Two queries, configured in data/publications.yml:
  cites    works whose reference list includes one of the seed publications
  mention  works whose indexed text contains the search word
Each record also gets `cites`: the list of `reference` bibtex keys cited by that
work (for building a citation graph against our reference papers).

The result is written to data/publications.json, which is committed: the build is
offline and every new or removed record shows up in the diff. Manual curations in
data/publications.json are preserved across runs:
  - `"curated": true` on a record preserves the whole record as-is
  - `"curated": ["field", ...]` preserves only the named fields while still
    refreshing all other fields from OpenAlex
No account or contact address is sent.
"""
import datetime
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "data"
API = "https://api.openalex.org/works"
FIELDS = "id,display_name,publication_year,type,doi,authorships,primary_location,referenced_works"
SKIP_TYPES = {"dataset", "paratext", "peer-review", "erratum", "retraction"}


def get(params):
    request = urllib.request.Request(f"{API}?{urllib.parse.urlencode(params)}",
                                     headers={"User-Agent": "docs-site-publications"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.URLError as error:
            if attempt == 3:
                raise SystemExit(f"OpenAlex request failed: {error}")
            time.sleep(5 * 2 ** attempt)


def works(query):
    cursor = "*"
    while cursor:
        page = get({"filter": query, "select": FIELDS, "per-page": 200, "cursor": cursor})
        yield from page["results"]
        cursor = page["meta"].get("next_cursor") if page["results"] else None


def clean(text):
    """Titles may carry HTML tags and entities."""
    return " ".join(re.sub(r"<[^>]+>", "", html.unescape(text or "")).split())


def title_key(title):
    plain = unicodedata.normalize("NFKD", title.lower())
    return re.sub(r"[^a-z0-9]", "", plain)


def seed_mapping(config):
    """Map OpenAlex seed work IDs (resolving any DOI keys) to target keys."""
    raw = config.get("seeds") or {}
    if isinstance(raw, dict):
        items = [(str(k).strip(), str(v).strip()) for k, v in raw.items()]
    else:
        items = [(str(k).strip(), str(k).strip()) for k in raw]

    seed_map = {}
    doi_targets = {}
    for key, target in items:
        clean_key = key.removeprefix("https://doi.org/").removeprefix("http://doi.org/")
        if clean_key.startswith("10."):
            doi_targets[clean_key.lower()] = target
        else:
            seed_map[key.rsplit("/", 1)[-1]] = target

    if doi_targets:
        # Resolve DOIs in batches; OpenAlex simply omits DOIs it does not index yet.
        dois = list(doi_targets)
        for i in range(0, len(dois), 25):
            batch = "|".join(dois[i:i + 25])
            page = get({"filter": f"doi:{batch}", "select": "id,doi", "per-page": 200})
            for work in page.get("results") or []:
                wid = work["id"].rsplit("/", 1)[-1]
                doi = (work.get("doi") or "").removeprefix("https://doi.org/").lower()
                if doi in doi_targets:
                    seed_map.setdefault(wid, doi_targets[doi])
    return seed_map


def record(work, seed_map):
    location = work.get("primary_location") or {}
    refs = (x.rsplit("/", 1)[-1] for x in (work.get("referenced_works") or []))
    cites = sorted({seed_map[r] for r in refs if r in seed_map})
    return {
        "id": work["id"].rsplit("/", 1)[-1],
        "title": clean(work.get("display_name")),
        "year": work.get("publication_year"),
        "type": work.get("type") or "other",
        "authors": [clean(a["author"]["display_name"]) for a in work.get("authorships") or []],
        "venue": clean((location.get("source") or {}).get("display_name")),
        "url": work.get("doi") or location.get("landing_page_url") or work["id"],
        "doi": (work.get("doi") or "").removeprefix("https://doi.org/").lower(),
        "cites": cites,
    }


def better(record):
    """Which of two versions of a work to show: published, with DOI and venue, latest."""
    return (record["type"] != "preprint", bool(record["doi"]), bool(record["venue"]),
            record["year"] or 0)


def collect(config):
    seed_map = seed_mapping(config)
    found = {}
    queries = {"cites": "cites:" + "|".join(seed_map),
               "mention": f"fulltext.search:{config['search']}"}
    for relation, query in queries.items():
        for work in works(query):
            wid = work["id"].rsplit("/", 1)[-1]
            item = found.setdefault(wid, {**record(work, seed_map), "relations": []})
            item["relations"].append(relation)

    excluded = {str(x).lower() for x in config.get("exclude") or []}
    own = {title_key(r["title"]) for r in config["reference"]}
    seeds = set(seed_map)
    unique = {}
    for item in found.values():
        key = title_key(item["title"])
        if (not key or item["type"] in SKIP_TYPES or item["id"] in seeds or key in own
                or item["id"].lower() in excluded or item["doi"] in excluded
                # the module releases deposited in repositories, typed as articles
                or re.match(r"kiparla.*transcripts$", key)):
            continue
        # generic titles ("Introduzione", "Conclusions") need the author too
        author = title_key(item["authors"][0].split()[-1]) if item["authors"] else ""
        key = (key, author)
        if other := unique.get(key):
            relations = sorted(set(item["relations"]) | set(other["relations"]))
            cites = sorted(set(item["cites"]) | set(other["cites"]))
            item = {**max(item, other, key=better), "relations": relations, "cites": cites}
        unique[key] = item
    return sorted(unique.values(), key=lambda r: (-(r["year"] or 0), title_key(r["title"])))


def apply_curated(items, existing, excluded):
    """Preserve records (`curated: true`) or specific fields (`curated: [...]`)
    edited manually in data/publications.json, keyed by record `id`."""
    curated_by_id = {}
    for old in existing:
        if old.get("curated") and old.get("id"):
            curated_by_id[old["id"]] = old

    merged = []
    seen_ids = set()
    for item in items:
        seen_ids.add(item["id"])
        old = curated_by_id.get(item["id"])
        if not old:
            merged.append(item)
            continue
        curated = old["curated"]
        if curated is True:
            merged.append(old)
        elif isinstance(curated, list):
            updated = dict(item)
            for field in curated:
                if field in old:
                    updated[field] = old[field]
            updated["curated"] = curated
            merged.append(updated)
        else:
            merged.append(item)

    for old_id, old in curated_by_id.items():
        if old_id in seen_ids:
            continue
        if old_id.lower() in excluded or (old.get("doi") or "").lower() in excluded:
            continue
        merged.append(old)

    return sorted(merged, key=lambda r: (-(r.get("year") or 0), title_key(r.get("title") or "")))


def main():
    config = yaml.safe_load((DATA / "publications.yml").read_text(encoding="utf-8"))
    target = DATA / "publications.json"
    existing_data = json.loads(target.read_text(encoding="utf-8")) if target.exists() else None
    excluded = {str(x).lower() for x in config.get("exclude") or []}
    items = collect(config)
    if existing_data:
        items = apply_curated(items, existing_data.get("works") or [], excluded)
        previous = len(existing_data["works"])
        # a sudden drop is more likely a problem at the source than reality
        if len(items) < 0.8 * previous and "--force" not in sys.argv:
            raise SystemExit(f"only {len(items)} works, {previous} before: not written (--force)")
    if existing_data and existing_data["works"] == items:
        print(f"{len(items)} works, no change")
        return
    target.write_text(json.dumps({"updated": datetime.date.today().isoformat(), "works": items},
                                 indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    cites = sum("cites" in r["relations"] for r in items)
    curated = sum(bool(r.get("curated")) for r in items)
    suffix = f", {curated} curated preserved" if curated else ""
    print(f"{len(items)} works: {cites} cite a reference publication, {len(items) - cites} only mention KIParla{suffix}")


if __name__ == "__main__":
    main()
