#!/usr/bin/env python3
"""Extract every example used in content/ from the module releases, in all formats.

A page asks for an excerpt with
    {{ example KIPasti KPS017 125-126 }}        module, conversation, unit or range (tu_id)
and this script writes data/examples/<module>_<conversation>_<units>.json from the
release recorded in data/snapshot/. Run it after adding an example or after a release.

    python scripts/sync_examples.py [--clone]

EAF, TSV, linear and translation files come from the release tag. Two more formats are
derived elsewhere and are included only when they match the excerpt:
  CoNLL-U            the KIParla Forest treebank
  NoSketch vertical  the local KIParla-NoSketch-Data checkout (skipped if absent)
"""
import argparse
import csv
import difflib
import io
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "data/examples"
REQUEST = re.compile(r"\{\{\s*example\s+([\w-]+)\s+(\w+)\s+(\d+(?:-\d+)?)\s*\}\}")


def show(repo, tag, path):
    run = subprocess.run(["git", "-C", str(repo), "show", f"{tag}:{path}"], capture_output=True, text=True)
    return run.stdout if run.returncode == 0 else None


def requests():
    found = set()
    for page in (SITE / "content").rglob("*.md"):
        # examples shown as code (in the instructions) are not requests
        text = re.sub(r"```.*?```|`[^`\n]*`", "", page.read_text(encoding="utf-8"), flags=re.S)
        found.update(REQUEST.findall(text))
    return sorted(found)


def from_eaf(xml, wanted):
    """Tiers and annotations of the wanted units, plus the matching piece of XML."""
    root = ET.fromstring(xml)
    slots = {s.get("TIME_SLOT_ID"): int(s.get("TIME_VALUE", 0)) for s in root.iter("TIME_SLOT")}
    tiers = {t.get("TIER_ID"): t for t in root.findall("TIER")}
    units, pieces, used_slots, all_units = [], {}, [], []
    for tier_id, tier in tiers.items():
        if not tier_id.startswith("ref@"):
            continue
        speaker = tier_id[4:]
        for ann in tier.iter("ALIGNABLE_ANNOTATION"):
            tu = (ann.findtext("ANNOTATION_VALUE") or "").strip()
            a, b = ann.get("TIME_SLOT_REF1"), ann.get("TIME_SLOT_REF2")
            all_units.append((slots[a], slots[b], tu, speaker, ann.get("ANNOTATION_ID")))
            if tu not in wanted:
                continue
            unit = {"tu_id": tu, "speaker": speaker, "start": slots[a], "end": slots[b], "values": {"ref": tu}}
            pieces.setdefault(tier_id, []).append(ann)
            used_slots += [a, b]
            for prefix in ("tx", "ft"):
                for child in tiers.get(f"{prefix}@{speaker}", []):
                    ref = child.find("REF_ANNOTATION")
                    if ref is not None and ref.get("ANNOTATION_REF") == ann.get("ANNOTATION_ID"):
                        unit["values"][prefix] = ref.findtext("ANNOTATION_VALUE") or ""
                        pieces.setdefault(f"{prefix}@{speaker}", []).append(ref)
            units.append(unit)
    lines = ["<TIME_ORDER>"]
    lines += [f'    <TIME_SLOT TIME_SLOT_ID="{s}" TIME_VALUE="{slots[s]}"/>'
              for s in sorted(set(used_slots), key=lambda s: slots[s])]
    lines += ["</TIME_ORDER>"]
    for tier_id, tier in tiers.items():  # file order
        if tier_id not in pieces:
            continue
        attributes = " ".join(f'{k}="{v}"' for k, v in tier.attrib.items())
        lines.append(f"<TIER {attributes}>")
        for ann in pieces[tier_id]:
            text = ET.tostring(ann, encoding="unicode").strip()
            body = "\n".join("        " + x.strip() for x in text.splitlines())
            lines += ["    <ANNOTATION>", body, "    </ANNOTATION>"]
        lines.append("</TIER>")
    units.sort(key=lambda u: (u["start"], int(u["tu_id"])))
    return units, "\n".join(lines)


def letters(line):
    speaker, _, text = line.partition("\t")
    return speaker + " " + re.sub(r"[^\w]", "", re.sub(r"\(\(.*?\)\)|\(\.\)", "", text)).lower()


# tsv2formats.py has no branch for this type: the linear files leave its tokens out
DROPPED = {"warning"}


def as_released(rows, header):
    """The enriched line the tools write for the rows of one unit (without the dropped
    tokens, and so without their separator either)."""
    col = {name: i for i, name in enumerate(header)}
    feats_col = "transcription_feats" if "transcription_feats" in col else "jefferson_feats"
    parts = []
    for row in rows:
        if row[col["type"]] not in DROPPED:
            parts.append(row[col["span"]])
        feats = row[col[feats_col]]
        sa = row[col["space_after"]] if "space_after" in col else feats
        if "ProsodicLink=Yes" in feats:
            parts.append("=")
        elif "SpaceAfter=No" not in sa:
            parts.append(" ")
    return re.sub(r" +", " ", "".join(parts).strip())


def linear_lines(enriched, orthographic, units):
    """The linear files have no unit ids: find each unit by speaker and text, then align
    the orthographic file, which leaves out units without words."""
    chosen, last = [], -1
    for unit in units:
        target = f"{unit['speaker']}\t{unit.get('linear', unit['values'].get('tx', ''))}"
        hits = [i for i, line in enumerate(enriched) if line == target and i not in chosen]
        if not hits:
            continue
        # the first unit of the excerpt may repeat elsewhere: use its position in time
        expected = last if last >= 0 else unit["position"]
        best = min(hits, key=lambda i: abs(i - expected))
        chosen.append(best)
        last = best
    chosen.sort()
    matcher = difflib.SequenceMatcher(a=[letters(x) for x in enriched], b=[letters(x) for x in orthographic],
                                      autojunk=False)
    mapping = {}
    for block in matcher.get_matching_blocks():
        for k in range(block.size):
            mapping[block.a + k] = block.b + k
    return [enriched[i] for i in chosen], [orthographic[mapping[i]] for i in chosen if i in mapping]


def conllu_sentences(treebank, conversation, token_ids, forms):
    found = []
    for path in sorted(treebank.glob("*.conllu")):
        document = None
        for block in path.read_text(encoding="utf-8").split("\n\n"):
            if m := re.search(r"^# document_id = (\S+)", block, re.M):
                document = m[1]
            if document != conversation:
                continue
            rows = [line.split("\t") for line in block.splitlines() if line and not line.startswith("#")]
            hits = []
            for row in rows:
                if len(row) == 10 and (m := re.search(r"(?:^|\|)KID=([^|]+)", row[9])):
                    ids = m[1].split(",")
                    if set(ids) & token_ids:
                        hits.append((row[1].lower(), forms.get(ids[0], "").lower()))
            # token ids may come from another version of the data: the words must agree too
            if hits and sum(a in b or b in a for a, b in hits if b) >= 0.6 * len(hits):
                found.append(re.sub(r"^# (newdoc|document_id|genre|degree|number|context|setting|channels|symmetry).*\n?",
                                    "", block.strip(), flags=re.M).strip())
    return "\n\n".join(found)


def nosketch_units(nosketch, conversation, units):
    wanted = {(u["start"], u["end"]) for u in units}
    for source in sorted(nosketch.glob("*/vertical/source")):
        if source.parts[-3] == "KIParla":
            continue
        found, keep, inside = [], False, False
        with source.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if line.startswith("<conversation "):
                    inside = f'code="{conversation}"' in line
                    if found:
                        break
                    if inside:
                        found.append(shorten(line))
                    continue
                if not inside:
                    continue
                if line.startswith("<transcription_unit "):
                    m = re.search(r'begin="(\d+)" end="(\d+)"', line)
                    keep = bool(m) and any(abs(int(m[1]) - a) <= 5 and abs(int(m[2]) - b) <= 5 for a, b in wanted)
                if keep:
                    found.append(shorten(line))
                if line.startswith("</transcription_unit>"):
                    keep = False
        if len(found) > 1:
            return "\n".join([*found, "</conversation>"])
    return ""


def shorten(line):
    """Long attribute values (links) would hide the structure."""
    line = line.rstrip("\n").rstrip("\t")
    if not line.startswith("<"):
        return line
    return re.sub(r'(\w+)="(https?://[^"]{30,})"', lambda m: f'{m[1]}="{m[2][:38]}…"', line)


def extract(module, conversation, span, repo, tag, treebank, nosketch):
    first, _, last = span.partition("-")
    wanted = {str(i) for i in range(int(first), int(last or first) + 1)}
    read = lambda path: show(repo, tag, path)
    xml, tsv = read(f"eaf/{conversation}.eaf"), read(f"tsv/{conversation}.vert.tsv")
    if not xml or not tsv:
        raise SystemExit(f"{module} {tag}: no eaf or tsv for {conversation}")
    units, snippet = from_eaf(xml, wanted)
    if len(units) != len(wanted):
        raise SystemExit(f"{module} {conversation} {span}: found {len(units)} of {len(wanted)} units")

    table = list(csv.reader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE))
    header, tu = table[0], table[0].index("tu_id")
    rows = [r for r in table[1:] if r[tu] in wanted]
    order = list(dict.fromkeys(r[tu] for r in table[1:]))
    for unit in units:
        unit["position"] = order.index(unit["tu_id"])

    omitted = [r[header.index("span")] for r in rows if r[header.index("type")] in DROPPED]
    for unit in units:
        mine = [r for r in rows if r[tu] == unit["tu_id"]]
        if any(r[header.index("type")] in DROPPED for r in mine):
            unit["linear"] = as_released(mine, header)

    enriched, orthographic = linear_lines(
        (read(f"linear-enriched/{conversation}.txt") or "").splitlines(),
        (read(f"linear-orthographic/{conversation}.txt") or "").splitlines(), units)
    for unit in units:
        del unit["position"]
        unit.pop("linear", None)

    data = {"module": module, "conversation": conversation, "units": span, "tag": tag,
            "eaf": units, "eaf_xml": snippet, "tsv": [header, *rows],
            "enriched": enriched, "orthographic": orthographic}
    if omitted:
        data["omitted_in_linear"] = omitted

    translations = read(f"translations/{conversation}.translations.json")
    if translations:
        entries = [e for e in json.loads(translations) if str(e.get("parent_tu_id")) in wanted]
        if entries:
            data["translations_json"] = json.dumps(entries, indent=2, ensure_ascii=False)
            text = (read(f"translations/{conversation}.translations.tsv") or "").splitlines()
            ids = {str(e["tu_id"]) for e in entries}
            if text:
                column = text[0].split("\t").index("tu_id")
                data["translations_tsv"] = "\n".join(
                    [text[0], *[x for x in text[1:] if x.split("\t")[column] in ids]])

    token, form = header.index("token_id"), header.index("form")
    forms = {r[token]: r[form] for r in rows}
    if treebank.exists() and (sentences := conllu_sentences(treebank, conversation, set(forms), forms)):
        data["conllu"] = sentences
    if nosketch.exists() and (vertical := nosketch_units(nosketch, conversation, units)):
        data["nosketch"] = vertical
    elif not nosketch.exists():  # keep what a previous local run found
        old = OUT / f"{module}_{conversation}_{span}.json"
        if old.exists() and (previous := json.loads(old.read_text(encoding="utf-8")).get("nosketch")):
            data["nosketch"] = previous
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--modules-dir", type=Path, default=SITE.parent / "moduli")
    parser.add_argument("--clone", action="store_true", help="use the clones made by sync_modules.py --clone")
    args = parser.parse_args()
    modules_dir = SITE / ".cache" if args.clone else args.modules_dir
    treebank = (SITE / ".cache" if args.clone else SITE.parent) / "UD_Italian-KIParlaForest"
    OUT.mkdir(exist_ok=True)
    wanted_files = set()
    for module, conversation, span in requests():
        tag = json.loads((SITE / f"data/snapshot/{module}.json").read_text())["tag"]
        data = extract(module, conversation, span, modules_dir / module, tag, treebank,
                       SITE.parent / "KIParla-NoSketch-Data")
        path = OUT / f"{module}_{conversation}_{span}.json"
        path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        wanted_files.add(path)
        extras = [k for k in ("translations_json", "conllu", "nosketch") if k in data]
        complete = len(data["enriched"]) == len(data["eaf"])
        print(f"{module:13} {conversation:9} {span:10} {' '.join(extras)}"
              + ("" if complete else "  WARNING: linear lines not all found"), file=sys.stdout)
    for stale in set(OUT.glob("*.json")) - wanted_files:
        stale.unlink()


if __name__ == "__main__":
    main()
