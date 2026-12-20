#!/usr/bin/env python3
"""Score every analysed church website against the criteria from the research.

The criteria are the measurable ones from 01-website-research.md: the patterns
that separate the sites doing well from the market average. Each rule is worth a
point; the total is a 0-100 "does the right thing" score.

Rules (weight):
  nav length          short menu is a differentiator          15
  newcomer nav        "I'm new" / visit / plan-your-visit     15
  families at top     children/youth in the menu              15
  worship times       services or Sunday in the menu          10
  two CTAs            more than one call to action            10
  substantive CTA     action verbs, not "find out more"       10
  people imagery      images present on the homepage           8
  live info           video or embed present                   5
  freshness           dated news / events headings             5
  search              search box exposed                        4
  meta description    present                                  3

Usage:
  python3 score.py                 # score site-analysis.jsonl
  python3 score.py --top 40        # also print the leaders
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "site-analysis.jsonl")
OUT = os.path.join(HERE, "scored.jsonl")

# Sites that are not independent church websites.
NON_CHURCH_HOST = re.compile(
    r"(achurchnearyou|acny\.uk|facebook|instagram|twitter|x\.com|youtube|"
    r"yelp|tripadvisor|google\.|goo\.gl|bit\.ly|linktr\.ee|wordpress\.com|"
    r"weebly|wixsite|squarespace|godaddysites|networksolution|cofemain|"
    r"churchofengland\.org)",
    re.I,
)
# Church of England primary/secondary schools share the same listings but are a
# different audience and a different site architecture.
SCHOOL = re.compile(
    r"(school|college|academy|primary|junior school|infant|prep school|"
    r"high school|middle school)",
    re.I,
)
SPAM = re.compile(
    r"(casino|gamstop|gamble|slots|bingo|curacao|curação|betfred|betway)", re.I
)

NEWCOMER = [
    "i'm new", "im new", "new here", "new to church", "new to us",
    "first time", "plan your visit", "planning your visit", "what to expect",
    "welcome", "visiting", "visit us", "find us", "how to find us",
]
FAMILIES = [
    "children", "youth", "kids", "family", "families", "messy church",
    "parent and toddler", "sunshine", "junior church", "0-5", "under 5",
    "children and young people",
]
WORSHIP = ["sunday", "services", "worship", "mass", "holy communion", "what happens"]
SUBSTANTIVE_CTA = [
    "join us", "plan your visit", "i'm new", "im new", "give", "donate",
    "book", "register", "sign up", "subscribe", "watch", "find out what",
    "come along", "come and see", "get in touch", "contact", "what's on",
    "whats on",
]
WEAK_CTA = ["find out more", "read more", "learn more", "more info", "click here"]
FRESHNESS = [
    "latest news", "what's on", "whats on", "upcoming", "events", "news",
    "this week", "calendar",
]

RULES = [
    ("nav_short", 15, "menu is 8 top-level items or fewer"),
    ("newcomer_nav", 15, "visit / new-here navigation in the menu"),
    ("families_top", 15, "children or families at the top level"),
    ("worship_nav", 10, "services or Sunday times in the menu"),
    ("two_ctas", 10, "more than one call to action on the homepage"),
    ("substantive_cta", 10, "CTA text names a visitor action"),
    ("imagery", 8, "images present on the homepage"),
    ("live_media", 5, "video or embed present"),
    ("freshness", 5, "dated news or events visible"),
    ("search", 4, "search box exposed"),
    ("meta_description", 3, "meta description present"),
]
MAX_SCORE = sum(w for _, w, _ in RULES)


# Accessibility skip-links and UI chrome are not navigation.
CHROME = re.compile(
    r"^(skip to (content|main|navigation)|menu( close)?|close( menu)?|"
    r"open menu.*|toggle.*|back|home|▲|▼|▶|↑|×|search|more|read more)$",
    re.I,
)


def clean_labels(record: dict) -> list[str]:
    """Top-level labels with skip-links and chrome removed."""
    out = []
    seen = set()
    for link in (record.get("topLevelNav") or []):
        label = str(link.get("t") or "").strip()
        if not label or CHROME.match(label):
            continue
        if label.lower() in seen:
            continue
        seen.add(label.lower())
        out.append(label)
    return out


def text_of(record: dict) -> str:
    """Lowercased concatenation of every nav label and heading on the page."""
    parts = [str(l.get("t", "")) for l in (record.get("navLinks") or [])]
    parts += [str(h.get("t", "")) for h in (record.get("headings") or [])]
    parts += [str(l.get("t", "")) for l in (record.get("topLevelNav") or [])]
    return " ".join(parts).lower()


def hrefs_of(record: dict) -> str:
    return " ".join(str(l.get("h", "")) for l in (record.get("navLinks") or [])).lower()


def classify(record: dict) -> str:
    """'church', 'school', 'spam' or 'not-a-church-site'."""
    url = record.get("url", "")
    title = record.get("title", "") or ""
    blob = url + " " + title
    if NON_CHURCH_HOST.search(url):
        return "not-a-church-site"
    if SPAM.search(blob):
        return "spam"
    if SCHOOL.search(blob):
        return "school"
    # A menu dominated by school vocabulary means the URL did not say so.
    lab = text_of(record)
    school_terms = sum(
        k in lab for k in ("admissions", "curriculum", "parents", "term dates", "school life")
    )
    if school_terms >= 3:
        return "school"
    return "church"


def score(record: dict) -> dict:
    """Apply every rule; return the earned rule names and total."""
    nav_text = text_of(record)
    href_text = hrefs_of(record)
    top_labels = " ".join(
        str(l.get("t", "")).lower() for l in (record.get("topLevelNav") or [])
    )
    top_hrefs = " ".join(
        str(l.get("h", "")).lower() for l in (record.get("topLevelNav") or [])
    )
    heading_text = " ".join(
        str(h.get("t", "")).lower() for h in (record.get("headings") or [])
    )
    # A handful of records carry non-string CTA values; coerce rather than crash.
    ctas = [str(c).lower() for c in (record.get("ctas") or []) if c]
    # Drop UI boilerplate before judging CTAs.
    real_ctas = [
        c
        for c in ctas
        if not re.search(
            r"skip to|menu|close|accept|reject|cookie|manage|toggle|submit|"
            r"^search$|^login$|^×$|^↑$|^back$",
            c,
        )
    ]

    # Count real menu items: the raw counter includes skip-links and chrome.
    labels = clean_labels(record)
    nav_count = len(labels) or (record.get("topLevelCount") or 0)
    earned = {}

    earned["nav_short"] = 0 < nav_count <= 8
    earned["newcomer_nav"] = any(k in nav_text or k in href_text for k in NEWCOMER)
    earned["families_top"] = any(k in top_labels or k in top_hrefs for k in FAMILIES)
    earned["worship_nav"] = any(k in nav_text or k in href_text for k in WORSHIP)
    earned["two_ctas"] = len(real_ctas) >= 2
    earned["substantive_cta"] = any(
        any(k in c for k in SUBSTANTIVE_CTA) and not any(k in c for k in WEAK_CTA)
        for c in real_ctas
    )
    earned["imagery"] = (record.get("images") or 0) >= 3
    earned["live_media"] = (record.get("videos") or 0) > 0
    earned["freshness"] = any(k in heading_text or k in nav_text for k in FRESHNESS)
    earned["search"] = bool(record.get("hasSearch"))
    earned["meta_description"] = bool((record.get("metaDescription") or "").strip())

    total = sum(w for key, w, _ in RULES if earned.get(key))
    return {
        "earned": {k: bool(v) for k, v in earned.items()},
        "score": total,
        "max": MAX_SCORE,
        "real_ctas": real_ctas,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=0, help="print the N best sites")
    ap.add_argument("--src", default=SRC)
    args = ap.parse_args()

    if not os.path.exists(args.src):
        print(f"missing {args.src}", file=sys.stderr)
        return 1

    records = []
    with open(args.src, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                records.append(json.loads(line))

    churches = []
    counts = {"church": 0, "school": 0, "spam": 0, "not-a-church-site": 0}
    for record in records:
        if not record.get("ok"):
            continue
        kind = classify(record)
        counts[kind] += 1
        if kind != "church":
            continue
        result = score(record)
        out = dict(record)
        out["kind"] = kind
        out.update(result)
        churches.append(out)

    churches.sort(key=lambda r: (-r["score"], -(r.get("bodyWords") or 0), r["url"]))

    with open(OUT, "w", encoding="utf-8") as fh:
        for record in churches:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"analysed {len(records)} records: {counts}")
    print(f"{len(churches)} church sites scored -> {os.path.basename(OUT)}")
    if churches:
        scores = [r["score"] for r in churches]
        mean = sum(scores) / len(scores)
        print(f"mean score {mean:.1f}/{MAX_SCORE}")
        for key, weight, label in RULES:
            hits = sum(1 for r in churches if r["earned"].get(key))
            print(f"  {100 * hits // len(churches):3d}%  ({hits:4d})  {label}")

    if args.top:
        print(f"\n--- top {args.top} ---")
        for r in churches[: args.top]:
            print(
                f"{r['score']:3d}  {r['url'][:56]:56s} "
                f"nav={r.get('topLevelCount', 0):2d} words={r.get('bodyWords', 0):5d}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())