#!/usr/bin/env python3
"""Collect per-conversation processing errors and warnings into data/known-issues.json.

    python scripts/sync_known_issues.py [--modules-dir ../moduli]

Reads each module's `tmp/process/json/summary.json` (produced by `tools/cli.py process`)
and writes a compact summary per conversation to `data/known-issues.json`. Empty fields
are omitted so the committed file stays small and readable.
"""
import argparse
import datetime
import json
from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parent.parent
DATA = SITE / "data"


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


def collect_module(name: str, modules_dir: Path) -> dict | None:
    summary_path = modules_dir / name / "tmp" / "process" / "json" / "summary.json"
    if not summary_path.is_file():
        return None
    raw = json.loads(summary_path.read_text(encoding="utf-8"))
    snapshot_path = DATA / "snapshot" / f"{name}.json"
    tag = None
    if snapshot_path.is_file():
        tag = json.loads(snapshot_path.read_text(encoding="utf-8")).get("tag")
    conversations = sorted((compact_entry(e) for e in raw), key=lambda c: c["code"])
    return {"tag": tag, "conversations": conversations}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--modules-dir", type=Path, default=SITE.parent / "moduli")
    args = parser.parse_args()

    registry = yaml.safe_load((DATA / "modules.yml").read_text(encoding="utf-8"))["modules"]
    target = DATA / "known-issues.json"
    existing = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}

    modules_out = {}
    for mod in registry:
        name = mod["name"]
        collected = collect_module(name, args.modules_dir)
        if collected is not None:
            modules_out[name] = collected
        elif name in (existing.get("modules") or {}):
            modules_out[name] = existing["modules"][name]

    if existing.get("modules") == modules_out:
        print("known-issues.json: no change")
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
    print(f"wrote {target.relative_to(SITE)} ({len(modules_out)} modules)")


if __name__ == "__main__":
    main()
