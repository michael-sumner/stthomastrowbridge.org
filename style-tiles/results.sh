#!/usr/bin/env bash
# Show the answers. Needs a login to the Cloudflare account that owns the database.
set -euo pipefail
cd "$(dirname "$0")"
wrangler d1 execute style-tile-choices --remote --json --command "SELECT * FROM choices ORDER BY sent_at" | python3 -c '
import json, sys
from collections import Counter
rows = json.load(sys.stdin)[0]["results"]
print(f"{len(rows)} answers")
for tile, n in Counter(r["base"] for r in rows).most_common():
    print(f"  {n}  {tile}")
for r in rows:
    print("\n" + (r["name"] or "No name given") + ", " + r["sent_at"][:16].replace("T", " ") + " UTC")
    print("  Base:   " + r["base"])
    if r["borrow"]: print("  Borrow: " + r["borrow"])
    for key, label in (("modern", "Traditional to Modern"), ("lively", "Quiet to Lively"), ("informal", "Formal to Informal"), ("decorative", "Plain to Decorative")):
        if r[key]: print("  " + label + ": " + str(r[key]) + " of 5")
    if r["works"]: print("  Works:  " + r["works"])
    if r["avoid"]: print("  Avoid:  " + r["avoid"])
'
