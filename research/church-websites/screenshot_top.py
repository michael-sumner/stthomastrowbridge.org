#!/usr/bin/env python3
"""Screenshot the current top scorers, for the inspirational-sites report.

Runs after a sweep: reads scored.jsonl, picks the highest-scoring church sites
that do not already have a screenshot, and captures their homepages through the
Aside REPL. Screenshots travel over stdout because the REPL sandbox filesystem
is ephemeral.

Usage:
  python3 screenshot_top.py            # top 12 without a shot
  python3 screenshot_top.py --count 20
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SCORED = os.path.join(HERE, "scored.jsonl")
SHOTS = os.path.join(HERE, "screenshots")
TIMEOUT = 420

SHOT_JS = """
// Parish sites with expired or self-signed certificates are common. Read-only
// sweep, so click through the warning instead of dropping the site.
async function openIgnoringErrors(url) {
  try {
    return await openTab(url);
  } catch (e) {
    try {
      const advanced = await page.evaluate(() => {
        const btn = document.querySelector("#details-button, #proceed-link, a.button");
        if (btn) { btn.click(); return true; }
        return false;
      });
      if (advanced) { await sleep(2500); return page; }
    } catch (e2) {}
    throw e;
  }
}
for (const url of globalThis.URLS) {
  try {
    await openIgnoringErrors(url);
    await sleep(2000);
    const buf = await page.screenshot({ fullPage: false, type: "jpeg", quality: 74 });
    const slug = url.replace(/^https?:\\/\\//, "").replace(/[^a-z0-9]+/gi, "-")
      .replace(/^-|-$/g, "").slice(0, 50);
    console.log("SHOT " + slug + " " + Buffer.from(buf).toString("base64"));
  } catch (e) {
    console.log("FAIL " + url);
  }
}
console.log("DONE");
"""


def slug_for(url: str) -> str:
    return (
        re.sub(r"[^a-z0-9]+", "-", re.sub(r"^https?://", "", url))
        .strip("-")
        .lower()[:50]
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=12)
    args = ap.parse_args()

    if not os.path.exists(SCORED):
        print(f"missing {SCORED}; run score.py first", file=sys.stderr)
        return 1
    os.makedirs(SHOTS, exist_ok=True)

    with open(SCORED, encoding="utf-8") as fh:
        records = [json.loads(line) for line in fh if line.strip()]

    todo = []
    for record in records:
        url = record["url"]
        if os.path.exists(os.path.join(SHOTS, slug_for(url) + ".jpg")):
            continue
        todo.append(url)
        if len(todo) >= args.count:
            break

    if not todo:
        print("every top scorer already has a screenshot")
        return 0

    script = "globalThis.URLS=" + json.dumps(todo) + ";\n" + SHOT_JS
    proc = subprocess.run(
        ["aside", "repl", "--agent", "claude-code", "--title", "church leader shots"],
        input=script,
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )
    output = proc.stdout + proc.stderr

    saved = 0
    for line in output.splitlines():
        if not line.startswith("SHOT "):
            continue
        parts = line[5:].split(" ", 1)
        if len(parts) != 2:
            continue
        try:
            data = base64.b64decode(parts[1])
        except Exception:  # noqa: BLE001
            continue
        with open(os.path.join(SHOTS, parts[0] + ".jpg"), "wb") as fh:
            fh.write(data)
        saved += 1

    print(f"captured {saved}/{len(todo)} leader screenshots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())