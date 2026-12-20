#!/usr/bin/env python3
"""Run one aside repl batch and capture its output into the repo.

The REPL sandbox filesystem is ephemeral, so analyze.js writes records and
screenshots to stdout and this script parses them back out:

  REC  <json array of site records>
  SHOT <slug> <base64 jpeg>

Usage: capture_batch.py <batch-number>
"""

from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = "/private/tmp/claude-501/s/075748988471/scratchpad"
OUT_JSONL = os.path.join(HERE, "site-analysis.jsonl")
OUT_SHOTS = os.path.join(HERE, "screenshots")

TIMEOUT = 420


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: capture_batch.py <batch-number>", file=sys.stderr)
        return 1

    tag = sys.argv[1].zfill(3)
    script = os.path.join(SCRATCH, f"batch_{tag}.js")
    if not os.path.exists(script):
        print(f"missing {script}; run make_batch.py", file=sys.stderr)
        return 1

    proc = subprocess.run(
        ["aside", "repl", "--agent", "claude-code", "--title", f"church nav b{tag}"],
        stdin=open(script, encoding="utf-8"),
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )
    output = proc.stdout + proc.stderr

    records = []
    shots = []
    for line in output.splitlines():
        if line.startswith("REC "):
            try:
                records.extend(json.loads(line[4:]))
            except json.JSONDecodeError as exc:
                print(f"  bad REC line: {exc}", file=sys.stderr)
        elif line.startswith("SHOT "):
            shots.append(line[5:])

    if not records:
        print(f"batch {tag}: no records captured", file=sys.stderr)
        print(output[-800:], file=sys.stderr)
        return 1

    # Merge into the running JSONL, replacing any earlier record for the same URL.
    existing: dict[str, dict] = {}
    if os.path.exists(OUT_JSONL):
        with open(OUT_JSONL, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                existing[rec.get("url", "")] = rec
    for rec in records:
        existing[rec.get("url", "")] = rec

    with open(OUT_JSONL, "w", encoding="utf-8") as fh:
        for url in sorted(existing):
            fh.write(json.dumps(existing[url], ensure_ascii=False) + "\n")

    os.makedirs(OUT_SHOTS, exist_ok=True)
    for entry in shots:
        parts = entry.split(" ", 1)
        if len(parts) != 2:
            continue
        slug, b64 = parts
        try:
            data = base64.b64decode(b64)
        except Exception as exc:  # noqa: BLE001
            print(f"  bad shot {slug}: {exc}", file=sys.stderr)
            continue
        with open(os.path.join(OUT_SHOTS, f"{slug}.jpg"), "wb") as fh:
            fh.write(data)

    ok = sum(1 for r in records if r.get("ok"))
    print(f"batch {tag}: {ok}/{len(records)} sites, {len(shots)} screenshots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())