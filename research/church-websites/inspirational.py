#!/usr/bin/env python3
"""Write the "doing it right" leaderboard from the scored analysis.

Reads scored.jsonl (produced by score.py) and emits 02-inspirational-sites.md:
the church websites that pass the most of the research criteria, with what each
one does well, so the redesign can copy the best in the market rather than the
average.

Usage:
  python3 inspirational.py              # top 25
  python3 inspirational.py --top 40
"""

from __future__ import annotations

import argparse
import json
import os
import re
import statistics
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "scored.jsonl")
OUT = os.path.join(HERE, "02-inspirational-sites.md")

RULE_LABELS = {
    "nav_short": "short menu (≤8 items)",
    "newcomer_nav": "newcomer navigation",
    "families_top": "families at top level",
    "worship_nav": "worship times in menu",
    "two_ctas": "two or more CTAs",
    "substantive_cta": "action-led CTA text",
    "imagery": "homepage imagery",
    "live_media": "video or embed",
    "freshness": "dated news visible",
    "search": "search exposed",
    "meta_description": "meta description",
}
# Criteria that matter most for a young family deciding whether to visit.
PRIORITY = [
    "newcomer_nav",
    "families_top",
    "nav_short",
    "substantive_cta",
    "two_ctas",
    "worship_nav",
    "freshness",
    "imagery",
]


CHROME = re.compile(
    r"^(skip to (content|main|navigation)|menu( close)?|close( menu)?|"
    r"open menu.*|toggle.*|back|home|▲|▼|▶|↑|×|search|more|read more)$",
    re.I,
)


def slug_for(url: str) -> str:
    """Match the filename screenshot_top.py writes."""
    return (
        re.sub(r"[^a-z0-9]+", "-", re.sub(r"^https?://", "", url))
        .strip("-")
        .lower()[:50]
    )


def top_labels(record: dict, limit: int = 8) -> list[str]:
    """Top-level menu labels, minus skip-links and UI chrome."""
    seen = []
    for link in record.get("topLevelNav", []):
        label = (link.get("t") or "").strip()
        if not label or CHROME.match(label):
            continue
        if label.lower() not in {s.lower() for s in seen}:
            seen.append(label)
        if len(seen) >= limit:
            break
    return seen


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=25)
    args = ap.parse_args()

    if not os.path.exists(SRC):
        print(f"missing {SRC}; run score.py first", file=sys.stderr)
        return 1

    with open(SRC, encoding="utf-8") as fh:
        records = [json.loads(line) for line in fh if line.strip()]

    if not records:
        print("no scored records", file=sys.stderr)
        return 1

    leaders = records[: args.top]
    total = len(records)
    scores = [r["score"] for r in records]
    mean = statistics.mean(scores)
    median = statistics.median(scores)

    # How the market compares on each criterion, for the "why these are
    # different" framing.
    market = {
        key: 100 * sum(1 for r in records if r["earned"].get(key)) // total
        for key in RULE_LABELS
    }
    leader_counts = Counter()
    for record in leaders:
        for key, earned in record["earned"].items():
            if earned:
                leader_counts[key] += 1

    lines = []
    add = lines.append
    add("# Inspirational church websites: doing most things right")
    add("")
    add(f"**Generated:** from `scored.jsonl`, {total} analysed church websites.")
    add(f"**Threshold:** the top {len(leaders)} by score out of 100.")
    add(f"**Market average:** {mean:.1f}/100 (median {median:.0f}).")
    add("")
    add("These sites pass the criteria that the majority fail. Copy them first.")
    add("")
    add("## How the market compares")
    add("")
    add("| Criterion | Market average | Among these leaders |")
    add("| --- | --- | --- |")
    for key in PRIORITY:
        label = RULE_LABELS[key]
        add(f"| {label} | {market[key]}% | {100 * leader_counts[key] // len(leaders)}% |")
    add("")
    add("## The leaders")
    add("")

    for rank, record in enumerate(leaders, 1):
        earned = [k for k in PRIORITY if record["earned"].get(k)]
        missed = [k for k in PRIORITY if not record["earned"].get(k)]
        nav = top_labels(record)
        add(f"### {rank}. {record.get('title') or record['url']}")
        add("")
        add("")
        add(f"- **URL:** {record['url']}")
        add(f"- **Score:** {record['score']}/100")
        add(
            f"- **Menu:** {len(nav)} top-level items, "
            f"{record.get('totalNavLinks', 0)} links total"
        )
        add(
            f"- **Homepage:** {record.get('bodyWords', 0)} words, "
            f"{record.get('images', 0)} images, "
            f"{len(record.get('ctas', []))} CTAs"
        )
        if nav:
            add("- **Top-level menu:** " + " · ".join(nav))
        shot = os.path.join("screenshots", slug_for(record["url"]) + ".jpg")
        if os.path.exists(os.path.join(HERE, shot)):
            add(f"![{record.get('title') or record['url']}]({shot})")
            add("")
        ctas = [c for c in record.get("real_ctas", []) if c][:5]
        if ctas:
            add("- **Calls to action:** " + "; ".join(f"“{c}”" for c in ctas))
        if earned:
            add("- **Does well:** " + ", ".join(RULE_LABELS[k] for k in earned))
        if missed:
            add("- **Gaps:** " + ", ".join(RULE_LABELS[k] for k in missed))
        add("")

    add("## What the leaders share")
    add("")
    for key in PRIORITY:
        share = 100 * leader_counts[key] // len(leaders)
        add(f"- **{RULE_LABELS[key]}** — {share}% of these, {market[key]}% of the market.")
    add("")
    add("## Caveats")
    add("")
    add("- Score measures published structure, not visitor behaviour. No traffic")
    add("  or conversion data was available.")
    add("- Homepage only. Deep pages were not crawled.")
    add("- Accessibility and page speed were not measured.")
    add("- A high score can reflect a small, simple site as much as a good one.")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    print(
        f"wrote {os.path.basename(OUT)}: {len(leaders)} leaders of {total} "
        f"(mean {mean:.1f}/100)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())