#!/usr/bin/env python3
"""Move batch results out of the Aside REPL sandbox into the repo.

The REPL can only write under ~/.aside/u/0/sessions/<id>/. This walks every
session directory, merges the site-analysis-*.jsonl files into one
site-analysis.jsonl, and copies the screenshots into research/church-websites/.
"""

from __future__ import annotations

import json
import os
import shutil
import sys

SESSIONS = os.path.expanduser("~/.aside/u/0/sessions")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "site-analysis.jsonl")
OUT_SHOTS = os.path.join(HERE, "screenshots")


def main() -> int:
    if not os.path.isdir(SESSIONS):
        print(f"no session directory at {SESSIONS}", file=sys.stderr)
        return 1

    records: dict[str, dict] = {}
    shots = 0

    for session in sorted(os.listdir(SESSIONS)):
        root = os.path.join(SESSIONS, session)
        if not os.path.isdir(root):
            continue
        for name in os.listdir(root):
            if not name.startswith("site-analysis-") or not name.endswith(".jsonl"):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    # Key on the URL so a re-run replaces rather than duplicates.
                    records[rec.get("url", name)] = rec

            shot_dir = os.path.join(root, "screenshots")
            if os.path.isdir(shot_dir):
                os.makedirs(OUT_SHOTS, exist_ok=True)
                for png in os.listdir(shot_dir):
                    if not png.endswith(".png"):
                        continue
                    shutil.copy2(
                        os.path.join(shot_dir, png), os.path.join(OUT_SHOTS, png)
                    )
                    shots += 1

    ordered = sorted(records.values(), key=lambda r: r.get("url", ""))
    with open(OUT_JSONL, "w", encoding="utf-8") as fh:
        for rec in ordered:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    ok = sum(1 for r in ordered if r.get("ok"))
    print(f"{len(ordered)} site records ({ok} ok), {shots} screenshots copied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())