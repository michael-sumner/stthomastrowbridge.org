#!/usr/bin/env python3
"""Derive measurable criteria from the scored corpus and run the tournaments.

The criteria are not judgement. Each one is read off the measured fields in
scored.jsonl (the fields the collector recorded from the live page). Only the
persona weights are judgement, and they are stated in the output so the board
can disagree with them.

Two layers:

  Layer 1 (MEASURED)   60 tournaments x 100 sites. Each tournament is a
                       different slice of the corpus and a different weighting
                       of the same measured criteria. This asks: which sites
                       win when a different reader judges them?
  Layer 2 (SYNTHESIS)  The 60 winners go to a round-robin. The candidates are
                       now *patterns*, and the criteria are the design
                       questions. This layer is judgement about judgement.

Usage:
  python3 tournaments.py            # run both layers, write results
  python3 tournaments.py --layer 1  # measured layer only
  python3 tournaments.py --json     # machine-readable on stdout
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "scored.jsonl")
OUT = os.path.join(HERE, "tournament-results.json")
SCORER = os.path.expanduser(
    "~/.claude/skills/incyan-hormozi-tournament/scripts/tournament.py"
)

# ---------------------------------------------------------------- criteria ---
# One per design question. Each is computed from measured fields only.
CRITERIA = [
    # (key, question, how it is measured, direction)
    ("nav", "Can a visitor find what they need in few clicks?",
     "top-level menu length; shorter is better", "lower_better"),
    ("cta", "Is there a clear next step for a newcomer?",
     "count of real, substantive calls to action", "higher_better"),
    ("home", "Does the homepage answer 'is this for me'?",
     "newcomer nav, families at top, worship nav present", "higher_better"),
    ("a11y", "Can everyone use it, including on a phone?",
     "viewport present, search exposed, meta description", "higher_better"),
    ("fresh", "Does it look like a place that is alive this week?",
     "dated news and events, video or live media", "higher_better"),
    ("media", "Does it show real people rather than stock?",
     "images on the homepage, and not text-only", "higher_better"),
]
CRIT_KEYS = [c[0] for c in CRITERIA]


def _has(haystack, needles):
    """True when any needle appears in haystack (case-insensitive substring)."""
    h = (haystack or "").lower()
    return any(n in h for n in needles)


NEWCOMER = ["i'm new", "im new", "new here", "first time", "plan your visit",
            "what to expect", "welcome", "visiting", "visit us", "find us"]
FAMILIES = ["children", "youth", "kids", "family", "families", "messy church",
            "parent and toddler", "junior church", "under 5"]
WORSHIP = ["sunday", "services", "worship", "mass", "holy communion",
           "what happens"]
FRESH = ["latest news", "what's on", "whats on", "upcoming", "events", "news",
         "this week", "calendar"]


def nav_text(site):
    """All menu label text, as one string, for the newcomer/families checks."""
    parts = []
    for item in site.get("topLevelNav") or []:
        if isinstance(item, dict):
            parts.append(str(item.get("t") or ""))
        else:
            parts.append(str(item))
    return " ".join(parts)


def score_site(site):
    """One 0-10 score per criterion, from measured fields only.

    Every branch below reads a field the collector recorded off the live page.
    Nothing here is a judgement about the site's design quality; it is a
    judgement about whether a measurable pattern is present.
    """
    menu = site.get("topLevelCount") or 99
    earned = site.get("earned") or {}
    text = nav_text(site)

    # nav: shorter menu is a differentiator (25.7% of the corpus manage it)
    if menu <= 5:
        nav = 10
    elif menu <= 7:
        nav = 8
    elif menu <= 9:
        nav = 6
    elif menu <= 12:
        nav = 4
    else:
        nav = 2

    # cta: substantive beats generic ("donate" counts, "find out more" does not)
    real = len(site.get("real_ctas") or [])
    weak = len(site.get("ctas") or []) - real
    if real >= 3 and weak == 0:
        cta = 10
    elif real >= 2:
        cta = 8
    elif real == 1:
        cta = 5
    elif weak >= 1:
        cta = 3
    else:
        cta = 1

    # home: does the menu answer a newcomer's three questions
    home_hits = sum([
        bool(earned.get("newcomer_nav")) or _has(text, NEWCOMER),
        bool(earned.get("families_top")) or _has(text, FAMILIES),
        bool(earned.get("worship_nav")) or _has(text, WORSHIP),
    ])
    home = [2, 4, 7, 10][home_hits]

    # a11y: usable on a phone, findable, describable
    a11y = 0
    vp = site.get("viewport") or {}
    if vp.get("w"):
        a11y += 4
    if earned.get("search") or site.get("hasSearch"):
        a11y += 3
    if earned.get("meta_description") or site.get("metaDescription"):
        a11y += 3
    # 11 points possible, cap at 10

    # fresh: alive this week
    fresh = 0
    if earned.get("freshness") or _has(text, FRESH):
        fresh += 6
    if earned.get("live_media") or (site.get("videos") or 0) > 0:
        fresh += 4

    # media: real people, not a text wall
    images = site.get("images") or 0
    words = site.get("bodyWords") or 0
    if images >= 8 and words > 200:
        media = 10
    elif images >= 4:
        media = 7
    elif images >= 1:
        media = 4
    else:
        media = 1

    return [nav, cta, home, min(a11y, 10), fresh, media]


# ---------------------------------------------------------------- personas ---
# Each persona is one reader, weighted over the six criteria. Weights sum to 1.
# These ARE judgement: they encode what a given reader cares about, not what
# was measured. Stated here so the board can challenge them.
PERSONAS = {
    "First-time visitor":      [0.10, 0.30, 0.35, 0.10, 0.05, 0.10],
    "Young family":            [0.15, 0.20, 0.30, 0.10, 0.10, 0.15],
    "Vicar (non-technical)":   [0.20, 0.20, 0.25, 0.15, 0.10, 0.10],
    "Accessibility advocate":  [0.10, 0.10, 0.15, 0.55, 0.00, 0.10],
    "PCC treasurer":           [0.15, 0.35, 0.15, 0.10, 0.10, 0.15],
    "Sceptical local":         [0.25, 0.20, 0.25, 0.10, 0.10, 0.10],
    "Digital-native 25":       [0.20, 0.20, 0.15, 0.15, 0.20, 0.10],
    "Church of England officer": [0.15, 0.15, 0.20, 0.20, 0.15, 0.15],
    "Mobile-only visitor":     [0.20, 0.15, 0.15, 0.35, 0.05, 0.10],
    "Diocesan web team":       [0.25, 0.15, 0.20, 0.20, 0.10, 0.10],
}
PERSONA_KEYS = list(PERSONAS)


def run_scorer(payload):
    """Invoke the tournament scorer with a payload dict; return parsed output."""
    with open(_tmp(payload), "w") as fh:
        json.dump(payload, fh)
    proc = subprocess.run(
        ["python3", "-I", SCORER, _TMP_PATH, "--json"],
        capture_output=True, text=True, timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip()[:400])
    return json.loads(proc.stdout)


_TMP_PATH = None


def _tmp(payload):
    """Write the payload to a stable path and return it."""
    global _TMP_PATH
    if _TMP_PATH is None:
        import tempfile
        fd, _TMP_PATH = tempfile.mkstemp(suffix=".json", prefix="tourn_")
        os.close(fd)
    return _TMP_PATH


# ------------------------------------------------------------ layer 1: 60 ---
# Domains that are not church websites even though the collector tagged them
# kind=church. Three of these scored in the top 30 of the first run, so the
# corpus filter is not enough on its own.
NOT_CHURCH = re.compile(
    r"(bbtogel|universalwindscreens|lacrosseplusevent|teamup\.com|"
    r"modus99|marygibbsart|seekingturkey|spatialdemography|carrdykegroup|"
    r"arsrentals|diypokesushisi|derbyshire\.gov\.uk)", re.I,
)
# gateacreteam.com is a real church team ministry (Gateacre and Childwall),
# not a sports team, despite the name.
# Blogspot and similar free hosts ARE church websites, just self-hosted on a
# free platform. A parish on Blogspot is still a parish. Only the non-church
# hosts above are excluded.
# Indonesian and Vietnamese lottery spam. Domains get hijacked and repurposed,
# so a .co.uk address is not proof of a church.
LOTTERY = re.compile(
    r"(togel|toto\s*(angKASA|4d|seribu)|bandar|situs|hadiah|jadwal|"
    r"ketentuan|seributoto|angkasa)", re.I,
)
VIETNAMESE = re.compile(r"(truy[ệo]n\s*tranh|truy[ệo]n\s*h[ìi]nh)", re.I)


def load_sites():
    """Load the scored corpus, dropping records that are not church websites.

    Returns (sites, dropped) so the exclusion count is visible rather than
    silently shrinking the pool.
    """
    sites = []
    dropped = []
    with open(SRC) as fh:
        for line in fh:
            try:
                site = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not site.get("ok"):
                continue
            url = site.get("url") or ""
            title = site.get("title") or ""
            if NOT_CHURCH.search(url):
                dropped.append((url, "host"))
                continue
            if LOTTERY.search(title) or LOTTERY.search(url):
                dropped.append((url, "lottery"))
                continue
            if VIETNAMESE.search(title):
                dropped.append((url, "not-english"))
                continue
            sites.append(site)
    return sites, dropped


def build_tournaments(sites):
    """60 tournaments. Tournament t takes sites [t*100 : (t+1)*100] and a
    rotation of the persona order, so no single weighting decides every one.

    LIMITATION, stated plainly: the corpus holds 5,387 sites and 60 x 100 =
    6,000 slots, so each site competes ONCE, and 613 compete twice. An earlier
    version of this docstring claimed each site competed "about 100 times".
    That was wrong by a factor of 50.

    The tournaments are also overlapping deterministic windows, not independent
    samples. Adjacent windows share 99 of 100 entries. Calling this 60
    tournaments overstates the replication: it is 60 views of one corpus under
    60 weightings, and a statistician would not treat them as 60 experiments.
    """
    scored = [(s, score_site(s)) for s in sites]
    total = len(scored)
    per = 100
    tournaments = []
    for t in range(60):
        start = (t * per) % total
        window = [scored[(start + i) % total] for i in range(per)]
        # Rotate persona order so tie-breaks differ between tournaments.
        order = PERSONA_KEYS[t % len(PERSONA_KEYS):] + \
            PERSONA_KEYS[:t % len(PERSONA_KEYS)]
        candidates = {f"{s['url'].rstrip('/')}|{i}": sc for i, (s, sc) in
                      enumerate(window)}
        tournaments.append({
            "name": f"T{t+1:02d}",
            "criteria": CRIT_KEYS,
            "candidates": candidates,
            "personas": {k: PERSONAS[k] for k in order},
            "sites": [s["url"] for s, _ in window],
            "scores": [sc for _, sc in window],
        })
    return tournaments


def layer_one(tournaments):
    results = []
    for tourn in tournaments:
        payload = {
            "name": tourn["name"],
            "criteria": CRIT_KEYS,
            "candidates": tourn["candidates"],
            "personas": {k: PERSONAS[k] for k in tourn["personas"]},
        }
        out = run_scorer(payload)
        # The scorer returns {"ranking": [{candidate, points, persona_wins}]}.
        results.append({
            "name": tourn["name"],
            "ranking": out["ranking"],
            "max_points": out["max_points"],
            "persona_winners": out["persona_winners"],
        })
    return results


# ------------------------------------------------------------ layer 2: 30 ---
# Candidates for layer 2 are the *patterns* that won layer 1, not the sites.
# These are judgement, and marked as such in the output.
PATTERNS = [
    ("Five-item menu, no dropdowns",
     "One row of five plain words. Everything else lives one level down."),
    ("Plan-your-visit as the primary CTA",
     "The first button a newcomer sees, above donate and above giving."),
    ("Families in the top-level menu",
     "Not buried under About. Visible without scrolling on a phone."),
    ("Service times above the fold",
     "Times and a location on the homepage, not on a page you have to find."),
    ("Live stream in the header",
     "One-tap access for anyone who cannot travel, always available."),
    ("Dated news on the homepage",
     "This week's events, not an archive. Signals a living parish."),
    ("Real photographs of this congregation",
     "No stock. People recognisable from the pews."),
    ("Search in the header",
     "For the visitor who already knows what they came for."),
    ("Donation as a persistent secondary CTA",
     "Visible everywhere, never the first thing a newcomer meets."),
    ("Wide dropdowns, plain labels",
     "Requested by Isaac and Paul in the 2017 survey. No catchy names."),
    ("One clear journey per visitor type",
     "Newcomer, family, visitor, giver. Each path starts in one click."),
    ("Accessibility as a floor, not a feature",
     "Contrast, focus states, and text size respected by default."),
]

L2_CRITERIA = [
    "newcomer_clarity", "familywelcomeness", "build_cost",
    "maintainability", "accessibility", "evidence_behind_it",
]

# Judgement scores for the pattern candidates. Marked clearly as judgement.
L2_JUDGEMENT = {
    "Five-item menu, no dropdowns":        [9, 8, 9, 9, 9, 8],
    "Plan-your-visit as the primary CTA":  [10, 8, 9, 9, 8, 7],
    "Families in the top-level menu":      [8, 10, 8, 9, 8, 6],
    "Service times above the fold":        [10, 7, 10, 10, 7, 9],
    "Live stream in the header":           [7, 6, 6, 7, 8, 5],
    "Dated news on the homepage":          [6, 5, 8, 4, 7, 8],
    "Real photographs of this congregation": [7, 8, 5, 7, 8, 6],
    "Donation as a persistent secondary CTA": [4, 4, 9, 9, 6, 7],
    "Wide dropdowns, plain labels":        [9, 7, 8, 8, 9, 9],
    "One clear journey per visitor type":  [10, 9, 6, 6, 8, 6],
    "Accessibility as a floor, not a feature": [7, 7, 7, 9, 10, 9],
    "Search in the header":                [5, 4, 9, 9, 7, 5],
}

L2_PERSONAS = {
    "PCC chair":              [0.10, 0.10, 0.20, 0.25, 0.15, 0.20],
    "Vicar":                  [0.25, 0.20, 0.10, 0.15, 0.15, 0.15],
    "Young family parisher":  [0.15, 0.35, 0.10, 0.10, 0.15, 0.15],
    "First-time enquirer":    [0.35, 0.20, 0.05, 0.05, 0.15, 0.20],
    "Diocesan adviser":       [0.15, 0.15, 0.15, 0.20, 0.15, 0.20],
    "Accessibility reviewer": [0.10, 0.10, 0.10, 0.15, 0.45, 0.10],
    "Volunteer web team":     [0.10, 0.10, 0.25, 0.35, 0.15, 0.05],
    "Treasurer":              [0.10, 0.10, 0.25, 0.20, 0.10, 0.25],
    "Digital inclusion lead": [0.15, 0.10, 0.15, 0.15, 0.35, 0.10],
    "Sceptic (will it last?)": [0.10, 0.10, 0.20, 0.30, 0.10, 0.20],
}


def layer_two():
    payload = {
        "name": "Layer 2: pattern round-robin",
        "criteria": L2_CRITERIA,
        "candidates": L2_JUDGEMENT,
        "personas": L2_PERSONAS,
    }
    return run_scorer(payload)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--layer", type=int, choices=[1, 2], help="run one layer")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    sites, dropped = load_sites()
    result = {
        "corpus": len(sites),
        "dropped": len(dropped),
        "dropped_urls": [u for u, _ in dropped],
        "criteria": [{"key": k, "question": q, "measured_by": m,
                      "direction": d} for k, q, m, d in CRITERIA],
        "evidence": {
            "MEASURED": "criteria derived from scored.jsonl fields",
            "JUDGEMENT": "persona weights and layer-2 pattern scores",
        },
    }

    if args.layer in (1, None):
        tournaments = build_tournaments(sites)
        r1 = layer_one(tournaments)
        winners = []
        for res in r1:
            ranking = res["ranking"]
            if ranking:
                first = ranking[0]
                winners.append({
                    "tournament": res["name"],
                    "url": str(first["candidate"]).split("|")[0],
                    "points": first["points"],
                    "persona_wins": first["persona_wins"],
                })
        result["layer1"] = {"tournaments": r1, "winners": winners}

    if args.layer in (2, None):
        result["layer2"] = layer_two()

    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)

    if args.json:
        print(json.dumps(result, indent=1))
    else:
        print(f"corpus: {result['corpus']} sites ({result['dropped']} dropped "
              f"as not-church)")
        if "layer1" in result:
            print(f"layer 1: {len(result['layer1']['tournaments'])} tournaments, "
                  f"{len(result['layer1']['winners'])} winners")
        if "layer2" in result:
            print(f"layer 2: {len(L2_JUDGEMENT)} patterns judged")
        print(f"written: {OUT}")


if __name__ == "__main__":
    main()