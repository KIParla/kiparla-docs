#!/usr/bin/env python3
"""Collect the publications that cite or mention KIParla from OpenAlex.

    python scripts/sync_publications.py

Two queries, configured in data/publications.yml:
  cites    works whose reference list includes one of the seed publications
  mention  works whose indexed text contains the search word
The result is written to data/publications.json, which is committed: the build is
offline and every new or removed record shows up in the diff. No account or contact
address is sent.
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
FIELDS = "id,display_name,publication_year,type,doi,authorships,primary_location"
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


def record(work):
    location = work.get("primary_location") or {}
    return {
        "id": work["id"].rsplit("/", 1)[-1],
        "title": clean(work.get("display_name")),
        "year": work.get("publication_year"),
        "type": work.get("type") or "other",
        "authors": [clean(a["author"]["display_name"]) for a in work.get("authorships") or []],
        "venue": clean((location.get("source") or {}).get("display_name")),
        "url": work.get("doi") or location.get("landing_page_url") or work["id"],
        "doi": (work.get("doi") or "").removeprefix("https://doi.org/").lower(),
    }


def better(record):
    """Which of two versions of a work to show: published, with DOI and venue, latest."""
    return (record["type"] != "preprint", bool(record["doi"]), bool(record["venue"]),
            record["year"] or 0)


def collect(config):
    found = {}
    queries = {"cites": "cites:" + "|".join(config["seeds"]),
               "mention": f"fulltext.search:{config['search']}"}
    for relation, query in queries.items():
        for work in works(query):
            item = found.setdefault(work["id"].rsplit("/", 1)[-1], {**record(work), "relations": []})
            item["relations"].append(relation)

    excluded = {str(x).lower() for x in config.get("exclude") or []}
    own = {title_key(r["title"]) for r in config["reference"]}
    seeds = set(config["seeds"])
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
            item = {**max(item, other, key=better), "relations": relations}
        unique[key] = item
    return sorted(unique.values(), key=lambda r: (-(r["year"] or 0), title_key(r["title"])))


def main():
    config = yaml.safe_load((DATA / "publications.yml").read_text(encoding="utf-8"))
    items = collect(config)
    target = DATA / "publications.json"
    if target.exists():
        previous = len(json.loads(target.read_text(encoding="utf-8"))["works"])
        # a sudden drop is more likely a problem at the source than reality
        if len(items) < 0.8 * previous and "--force" not in sys.argv:
            raise SystemExit(f"only {len(items)} works, {previous} before: not written (--force)")
    if target.exists() and json.loads(target.read_text(encoding="utf-8"))["works"] == items:
        print(f"{len(items)} works, no change")
        return
    target.write_text(json.dumps({"updated": datetime.date.today().isoformat(), "works": items},
                                 indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    cites = sum("cites" in r["relations"] for r in items)
    print(f"{len(items)} works: {cites} cite a reference publication, {len(items) - cites} only mention KIParla")


if __name__ == "__main__":
    main()
