#!/usr/bin/env python3
"""Collect per-conversation processing issues into data/known-issues.json
and per-module occurrence details into data/known-issues/<module>.json.

    python scripts/sync_known_issues.py [--modules-dir ../moduli]

Reads each module's `tmp/process/json/summary.json` and `tmp/process/csv/*.csv`
(produced by `tools/cli.py process`).
"""
import argparse
import csv
import datetime
import json
import re
from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parent.parent
DATA = SITE / "data"
DETAILS_DIR = DATA / "known-issues"

_CSV_TEXT_W_MAP = {
    "W:normalized_spaces": "UNEVEN_SPACES",
    "W:numbers": "NUMBERS",
    "W:accents": "ACCENTS",
    "W:non_jefferson": "SYMBOL_NOT_ALLOWED",
    "W:pauses_trim": "TRIM_PAUSES",
    "W:prosodic_trim": "TRIM_PROSODICLINKS",
    "W:switches": "SWITCHES",
}


def compact_entry(entry: dict) -> dict:
    item = {"code": entry["transcript"]}
    errors = {k: v for k, v in sorted((entry.get("ERRORS") or {}).items()) if v}
    if errors:
        item["errors"] = errors
    token_errors = sum((s.get("tokens-err") or 0) for s in (entry.get("speakers") or {}).values())
    if token_errors:
        item["token_errors"] = token_errors
    audio = entry.get("AUDIO_CHECK") or {}
    if audio.get("status") in ("overrun", "underrun"):
        item["audio"] = {
            "status": audio["status"],
            "diff_s": round(audio.get("difference_seconds") or 0),
        }
    warnings = {k: v for k, v in sorted((entry.get("WARNINGS") or {}).items()) if v}
    if warnings:
        item["warnings"] = warnings
    return item


def _infer_extra_rules(orig: str, norm: str, existing: list[str]) -> list[str]:
    rules = list(existing)
    if "((" in orig and re.search(r"\(\([^)]* [^)]*\)\)", orig) and not re.search(r"\(\([^)]* [^)]*\)\)", norm):
        rules.append("META_TAGS")
    if "#_" in orig and (re.search(r"\[#_ ?", orig) or re.search(r"(?<!\S)#_(?=\S)|(?<=\S)#_(?=\s|$)", orig)):
        if "#_ " in norm:
            rules.append("HASH_UNIT_SPACE")
    if ("  " in orig or "\t" in orig) and "  " not in norm:
        rules.append("MULTIPLE_SPACES")
    if not rules:
        rules.append("WORD_CORRECTIONS")
    return sorted(set(rules))


def collect_details(name: str, modules_dir: Path, raw_summary: list[dict]) -> dict:
    errs = []
    for d in sorted(raw_summary, key=lambda x: x["transcript"]):
        tr = d["transcript"]
        for occ in d.get("ERROR_DETAILS") or []:
            errs.append([tr, occ["tu_id"], occ["speaker"], occ["rule"], occ["text"]])
        for occ in d.get("ERROR_TOKENS") or []:
            errs.append([tr, occ["tu_id"], occ["speaker"], "TOKEN_ERROR", occ.get("context") or "", occ.get("span") or ""])

    norms = []
    csv_dir = modules_dir / name / "tmp" / "process" / "csv"
    if csv_dir.is_dir():
        for csv_path in sorted(csv_dir.glob("*.csv")):
            tr = csv_path.stem
            with csv_path.open(encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f, delimiter="\t"):
                    orig, text = row.get("original", ""), row.get("text", "")
                    if orig == text:
                        continue
                    rules = [
                        canon for col, canon in _CSV_TEXT_W_MAP.items()
                        if row.get(col, "0") not in ("0", "False", "_", "")
                    ]
                    rules = _infer_extra_rules(orig, text, rules)
                    norms.append([tr, int(row["tu_id"]), row["speaker"], rules, orig, text])
    return {"errors": errs, "normalizations": norms}


def collect_module(name: str, modules_dir: Path) -> tuple[dict, dict] | None:
    summary_path = modules_dir / name / "tmp" / "process" / "json" / "summary.json"
    if not summary_path.is_file():
        return None
    raw = json.loads(summary_path.read_text(encoding="utf-8"))
    snapshot_path = DATA / "snapshot" / f"{name}.json"
    tag = None
    if snapshot_path.is_file():
        tag = json.loads(snapshot_path.read_text(encoding="utf-8")).get("tag")
    conversations = sorted((compact_entry(e) for e in raw), key=lambda c: c["code"])
    details = collect_details(name, modules_dir, raw)
    return {"tag": tag, "conversations": conversations}, details


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--modules-dir", type=Path, default=SITE.parent / "moduli")
    args = parser.parse_args()

    registry = yaml.safe_load((DATA / "modules.yml").read_text(encoding="utf-8"))["modules"]
    target = DATA / "known-issues.json"
    existing = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    DETAILS_DIR.mkdir(parents=True, exist_ok=True)

    modules_out = {}
    for mod in registry:
        name = mod["name"]
        res = collect_module(name, args.modules_dir)
        if res is not None:
            collected, details = res
            modules_out[name] = collected
            detail_path = DETAILS_DIR / f"{name}.json"
            detail_path.write_text(json.dumps(details, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        elif name in (existing.get("modules") or {}):
            modules_out[name] = existing["modules"][name]

    if existing.get("modules") == modules_out:
        print("known-issues: updated detail files (summary unchanged)")
        return

    payload = {"updated": datetime.date.today().isoformat(), "modules": modules_out}
    lines = ['{', f' "updated": {json.dumps(payload["updated"])},', ' "modules": {']
    mod_names = list(modules_out)
    for mi, name in enumerate(mod_names):
        m = modules_out[name]
        lines.append(f'  {json.dumps(name)}: {{')
        lines.append(f'   "tag": {json.dumps(m["tag"])},')
        lines.append('   "conversations": [')
        convs = m["conversations"]
        for ci, conv in enumerate(convs):
            comma = "," if ci + 1 < len(convs) else ""
            lines.append(f'    {json.dumps(conv, ensure_ascii=False)}{comma}')
        lines.append('   ]')
        comma = "," if mi + 1 < len(mod_names) else ""
        lines.append(f'  }}{comma}')
    lines.extend([' }', '}'])
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {target.relative_to(SITE)} and {DETAILS_DIR.relative_to(SITE)}/ ({len(modules_out)} modules)")


if __name__ == "__main__":
    main()
