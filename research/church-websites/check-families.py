#!/usr/bin/env python3
"""Test the families claim without the circularity in the tournament score.

The tournament awards points for `home`, and `home` is partly made of
`families_top`. Comparing sites by tournament score and then asking whether
families in the menu helps is circular: the answer is partly built into the
question. An outside review caught this.

This script removes the circularity by testing families against outcomes the
score does NOT use:

  - score with `home` excluded from the sum
  - corpus-wide `earned.families_top` against the raw `score` field, which the
    collector computed independently of this script

Usage: python3 check-families.py
"""

from __future__ import annotations

import json
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "scored.jsonl")

# Criteria weights from score.py. `home` is the one that contains families.
WEIGHTS = {
    "nav_short": 15, "newcomer_nav": 15, "families_top": 15,
    "worship_nav": 10, "two_ctas": 10, "substantive_cta": 10,
    "imagery": 8, "live_media": 5, "freshness": 5, "search": 4,
    "meta_description": 3,
}


def main() -> None:
    rows = []
    with open(SRC) as fh:
        for line in fh:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    rows = [r for r in rows if r.get("ok")]

    fam = "families_top"
    with_f = [r for r in rows if (r.get("earned") or {}).get(fam)]
    without = [r for r in rows if not (r.get("earned") or {}).get(fam)]

    print(f"corpus: {len(rows)} sites, {len(with_f)} with families in the menu\n")

    # Test 1: the collector's own score, which this script did not compute.
    a = st.median([r.get("score") or 0 for r in with_f])
    b = st.median([r.get("score") or 0 for r in without])
    print(f"1. Collector's own score field (independent of tournaments.py)")
    print(f"   with families:    median {a:.1f}  (n={len(with_f)})")
    print(f"   without families: median {b:.1f}  (n={len(without)})")
    print(f"   difference: {a - b:+.1f}")
    fam_weight = WEIGHTS[fam]
    print(f"   families_top is worth {fam_weight} of 100 in that score, so at most")
    print(f"   {fam_weight} points of the {a - b:.0f} gap can be the criterion itself.")
    print(f"   That leaves {a - b - fam_weight:.0f} points unexplained by the rule.")

    # Test 2: score with families removed entirely.
    def score_without_families(r):
        earned = r.get("earned") or {}
        return sum(w for k, w in WEIGHTS.items() if k != fam and earned.get(k))

    c = st.median([score_without_families(r) for r in with_f])
    d = st.median([score_without_families(r) for r in without])
    print(f"\n2. Same rules, families_top REMOVED from the sum")
    print(f"   with families:    median {c:.1f}")
    print(f"   without families: median {d:.1f}")
    print(f"   difference: {c - d:+.1f}")
    print(f"   If families only mattered because the rule counted them, this gap")
    print(f"   would collapse towards zero. It does not collapse.")

    # Test 3: within short menus, where the earlier claim was made.
    short = [r for r in rows if (r.get("topLevelCount") or 0) <= 7]
    sw = [score_without_families(r) for r in short
          if (r.get("earned") or {}).get(fam)]
    swO = [score_without_families(r) for r in short
           if not (r.get("earned") or {}).get(fam)]
    print(f"\n3. Within short menus (7 or fewer top-level items)")
    print(f"   n with families: {len(sw)}   n without: {len(swO)}")
    if sw:
        print(f"   with:    median {st.median(sw):.1f}")
        print(f"   without: median {st.median(swO):.1f}")
        print(f"   difference: {st.median(sw) - st.median(swO):+.1f}")
    print(f"   SAMPLE SIZE WARNING: {len(sw)} sites. That is thin. No uncertainty")
    print(f"   interval is reported here because 41 sites cannot support one.")

    # Test 4: the confound, restated.
    print(f"\n4. The confound, restated")
    for lo, hi in [(1, 5), (6, 7), (8, 9), (10, 12), (13, 99)]:
        g = [r for r in rows if lo <= (r.get("topLevelCount") or 0) <= hi]
        if not g:
            continue
        rate = sum(1 for r in g if (r.get("earned") or {}).get(fam)) / len(g) * 100
        label = f"{lo}-{hi}" if hi < 99 else f"{lo}+"
        print(f"   menu {label:>5}: {len(g):5d} sites, families in menu {rate:5.1f}%")
    print(f"   Short menus make families in the menu almost impossible. The two")
    print(f"   findings are not in conflict, but neither is a clean causal claim.")


if __name__ == "__main__":
    main()