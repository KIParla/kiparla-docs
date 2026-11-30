#!/usr/bin/env python3
"""Snapshot what each module *released* into data/snapshot/<module>.json.

Reads the latest v* tag with `git archive`: the working tree and the checked-out
branch of the module repositories are never touched. The snapshot is committed,
so the site builds offline and a data change shows up as a diff.

    python scripts/sync_modules.py                 # clones in ../moduli
    python scripts/sync_modules.py --clone         # clone from GitHub into .cache/
"""
import argparse
import csv
import io
import json
import re
import subprocess
import tarfile
from collections import Counter
from pathlib import Path

import yaml

from balance import balance

SITE = Path(__file__).resolve().parent.parent


def git(repo, *args, binary=False):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=not binary).stdout


def read_tsv(text):
    return list(csv.DictReader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE))


def seconds(hms):
    try:
        h, m, s = hms.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    except ValueError:
        return 0


def marker_of(span):
    if span.startswith("#_ ") or span == "#_":
        return "#_"
    if span.startswith("# "):
        return "#"
    if span.startswith("#*"):
        return "#*word"
    if re.match(r"#[^\s_]", span):
        return "#word"
    if re.match(r"\$\w", span):
        return "$word"
    return None


def is_speaker(code):
    """Placeholders of unidentified speakers and the environment tier are not participants."""
    return set(code) != {"?"} and code != "environment"


def check(table, rows, schema):
    """Differences between the released metadata and the core schema."""
    issues = []
    columns = list(rows[0]) if rows else []
    known = {f["name"]: f for f in schema[table]}
    for f in schema[table]:
        if f["scope"] != "module" and f["name"] not in columns:
            issues.append(f"{table}: {f['scope']} field `{f['name']}` is missing")
    for col in columns:
        if col not in known:
            issues.append(f"{table}: field `{col}` is not in the schema")
            continue
        allowed = known[col].get("values")
        if not allowed:
            continue
        bad = Counter()
        for row in rows:
            if table == "participants" and not is_speaker(row["code"]):
                continue
            raw = (row[col] or "").strip()
            parts = raw.split(";") if known[col].get("multiple") else [raw]
            for value in (p.strip() for p in parts):
                if value != "N/A" and value.split(":")[0] not in allowed:
                    bad[value or "(empty)"] += 1
        if bad:
            shown = ", ".join(f"`{v}` ({n})" for v, n in bad.most_common(5))
            more = f" and {len(bad) - 5} more" if len(bad) > 5 else ""
            issues.append(f"{table}: `{col}` has values outside the list: {shown}{more}")
    return issues


def changelog_md(text):
    """Strip the page title and convert legacy AsciiDoc changelogs to Markdown."""
    text = re.sub(r"^(?:=|#) .*$", "", text, count=1, flags=re.M)
    text = re.sub(r"^(=+) ", lambda m: "#" * len(m[1]) + " ", text, flags=re.M)
    text = re.sub(r"link:(\S+?)\[([^\]]*)\]", r"[\2](\1)", text)
    return text.strip()


def snapshot(name, repo, schema, treebank):
    tags = git(repo, "tag", "-l", "v*", "--sort=-v:refname").split()
    if not tags:
        raise SystemExit(f"{name}: no v* tag")
    tag = tags[0]
    data = {"name": name, "tag": tag,
            "date": git(repo, "log", "-1", "--format=%cs", tag).strip()}
    files = {}
    archive = git(repo, "archive", "--format=tar", tag, binary=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        for member in tar:
            if member.isfile() and re.match(
                    r"(metadata/.*\.tsv|tsv/.*\.vert\.tsv|translations/.*|CHANGELOG\.md|docs/.*changelog\.adoc|CITATION\.cff)$",
                    member.name):
                files[member.name] = tar.extractfile(member).read().decode("utf-8", "replace")

    meta = {t: read_tsv(files.get(f"metadata/{t}.tsv", "")) for t in ("conversations", "participants")}
    people = [p for p in meta["participants"] if is_speaker(p["code"])]
    data["columns"] = {t: list(rows[0]) if rows else [] for t, rows in meta.items()}
    data["conversations"] = len(meta["conversations"])
    data["speakers"] = len(people)
    data["hours"] = round(sum(seconds(c.get("duration", "")) for c in meta["conversations"]) / 3600, 1)
    data["types"] = dict(Counter(c.get("type", "") for c in meta["conversations"]).most_common())

    tokens, markers, headers, variation = 0, Counter(), Counter(), False
    types, pseudonymised = Counter(), 0
    names = [k for k in files if k.startswith("tsv/")]
    tsvs = [files[k] for k in names]
    usage = {}  # (conversation, speaker) -> [speaking seconds, linguistic tokens]
    for path, text in zip(names, tsvs):
        code = Path(path).name.removesuffix(".vert.tsv")
        rows = read_tsv(text)
        units = {}  # tu_id -> [speaker, begin, end]
        for row in rows:
            align = dict(re.findall(r"(Begin|End)=([\d.]+)", row.get("align") or ""))
            unit = units.setdefault(row.get("tu_id"), [row.get("speaker"), None, None])
            if "Begin" in align:
                unit[1] = float(align["Begin"])
            if "End" in align:
                unit[2] = float(align["End"])
            entry = usage.setdefault((code, row.get("speaker")), [0.0, 0])
            if row.get("type") in ("linguistic", "anonymized"):
                entry[1] += 1
        for speaker, begin, end in units.values():
            if begin is not None and end is not None and end > begin:
                usage[(code, speaker)][0] += end - begin
        if rows:
            headers[tuple(rows[0])] += 1
        for row in rows:
            # pseudonymized items are linguistic tokens; releases may still give them a type
            # of their own, `anonymized`
            kind = "linguistic" if row.get("type") == "anonymized" else row.get("type")
            types[kind] += 1
            feats = row.get("transcription_feats") or row.get("jefferson_feats") or ""
            if "Anonymized=Yes" in feats:
                pseudonymised += 1
            if kind == "linguistic":
                tokens += 1
            if "Code=" in (row.get("code_variation") or ""):
                variation = True
            if m := marker_of(row.get("span") or ""):
                markers[m] += 1
    data["balance"] = balance(meta["conversations"], meta["participants"], usage, seconds)

    cff = yaml.safe_load(files.get("CITATION.cff", "")) or {}
    # a few files have given and family names swapped: keep both, in the written order
    data["authors"] = [" ".join(filter(None, (a.get("given-names"), a.get("family-names"))))
                       for a in cff.get("authors", [])]
    data["doi"] = next((i["value"] for i in cff.get("identifiers", []) if i.get("type") == "doi"), "")
    data["license"] = cff.get("license", "")
    codes = sorted(Path(k).name.removesuffix(".vert.tsv") for k in names)
    data["sample"] = codes[0] if codes else ""
    data["treebank"] = sorted(set(codes) & treebank)

    translated = any(k.startswith("translations/") and k.endswith(".json") for k in files)
    data["tsv_files"] = len(tsvs)
    data["tokens"] = tokens
    data["token_types"] = dict(types.most_common())
    data["pseudonymised"] = pseudonymised
    data["tsv_columns"] = list(headers.most_common(1)[0][0]) if headers else []
    data["markers"] = dict(markers)
    data["level"] = 2 if translated else 1 if variation else 0

    data["issues"] = [i for t, rows in meta.items() for i in check(t, rows, schema)]
    if not tsvs:
        data["issues"].append(f"no `tsv/*.vert.tsv` file in release {tag}")
    elif len(headers) > 1:
        data["issues"].append(f"the tsv files have {len(headers)} different headers")
    # the changelog entry of a release is committed on main *after* the tag
    log = files.get("CHANGELOG.md") or next(
        (v for k, v in files.items() if k.endswith("changelog.adoc")), "")
    ref = "origin/main"
    try:
        if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", "origin/main", "main"],
                          capture_output=True).returncode == 0:
            ref = "main"
    except OSError:
        pass
    for candidate in ("CHANGELOG.md", "docs/modules/ROOT/pages/changelog.adoc"):
        try:
            log = git(repo, "show", f"{ref}:{candidate}")
            break
        except subprocess.CalledProcessError:
            pass
    data["changelog"] = changelog_md(log)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--modules-dir", type=Path, default=SITE.parent / "moduli")
    parser.add_argument("--clone", action="store_true", help="clone from github.com/KIParla")
    parser.add_argument("--treebank-dir", type=Path, default=SITE.parent / "UD_Italian-KIParlaForest")
    args = parser.parse_args()
    schema = yaml.safe_load((SITE / "data/metadata.yml").read_text())
    registry = yaml.safe_load((SITE / "data/modules.yml").read_text())["modules"]
    treebank = set()
    for conllu in args.treebank_dir.glob("*.conllu"):
        treebank |= set(re.findall(r"^# document_id = (\S+)", conllu.read_text(encoding="utf-8"), re.M))
    out = SITE / "data/snapshot"
    out.mkdir(exist_ok=True)
    if args.clone:
        args.treebank_dir = SITE / ".cache/UD_Italian-KIParlaForest"
        if not args.treebank_dir.exists():
            subprocess.run(["git", "clone", "--quiet", "--depth=1",
                            "https://github.com/UniversalDependencies/UD_Italian-KIParlaForest.git",
                            str(args.treebank_dir)], check=True)
            treebank = {d for c in args.treebank_dir.glob("*.conllu")
                        for d in re.findall(r"^# document_id = (\S+)", c.read_text(encoding="utf-8"), re.M)}
    for module in registry:
        name = module["name"]
        repo = args.modules_dir / name
        if args.clone:
            repo = SITE / ".cache" / name
            if repo.exists():
                git(repo, "fetch", "--quiet", "--tags", "--force")
            else:
                subprocess.run(["git", "clone", "--quiet", "--no-checkout",
                                f"https://github.com/KIParla/{name}.git", str(repo)], check=True)
        data = snapshot(name, repo, schema, treebank)
        (out / f"{name}.json").write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{name:14} {data['tag']:8} {data['conversations']:4} conv {data['speakers']:4} spk "
              f"{data['hours']:6} h {data['tokens']:8} tok  level {data['level']}  "
              f"{len(data['issues'])} issues")


if __name__ == "__main__":
    main()
