#!/usr/bin/env python3
"""Generate ten options, each traceable to tournament evidence.

The existing option-a/b/c set answers "how should the homepage and navigation
be arranged". This set answers a different question: which of the measured
patterns should the parish commit to. Every option below states the evidence
behind it, and the evidence tag says whether that evidence is measured or my
judgement.

Options are not ten random variations. They are the design decisions the data
actually leaves open, each resolved one way, so the board is choosing between
positions rather than between pictures.
"""

from __future__ import annotations

import os
import re

from build import CSS, box, cards, img, page, prefix

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- evidence ---
# Each option declares what backs it. Shown on the page so the board can see
# which options rest on 5,387 websites and which rest on my judgement.
EVIDENCE = {
    "measured": "Backed by the 5,387-site tournament. MEASURED.",
    "mixed": "Partly measured, partly judgement. See the tag below.",
    "judgement": "My judgement, no data behind it. JUDGEMENT.",
}

NAV_5 = [
    ("What's On", "/whats-on/"),
    ("Worship", "/worship/"),
    ("Children & Families", "/families/"),
    ("Life Events", "/life-events/"),
    ("About", "/about/"),
]
NAV_4 = [
    ("What's On", "/whats-on/"),
    ("Worship", "/worship/"),
    ("Family", "/families/"),
    ("About", "/about/"),
]
NAV_6 = [
    ("What's On", "/whats-on/"),
    ("Worship", "/worship/"),
    ("Children & Families", "/families/"),
    ("Community", "/community/"),
    ("Life Events", "/life-events/"),
    ("About", "/about/"),
]
NAV_PLAIN = [
    ("Sunday", "/worship/"),
    ("Midweek", "/midweek/"),
    ("Groups", "/groups/"),
    ("Life Events", "/life-events/"),
    ("About", "/about/"),
]

UTILITY = [("Safeguarding", "/safeguarding/"), ("Contact", "/contact/"),
           ("Search", "/search/")]

# The service times, event names and dates below are invented. The parish has
# not confirmed them. Every option that shows them carries this notice, because
# a board reading a wireframe could otherwise mistake a placeholder for a fact.
ILLUSTRATIVE = (
    '<p><small><em>Illustrative content. Service times, event names and dates '
    "are placeholders, not confirmed parish details.</em></small></p>"
)

TIMES_HERO = f"""<div class="box solid">
<span class="label">ABOVE THE FOLD</span>
<h1>Come and see what Sunday is like</h1>
<p><strong>Sundays 9.00am and 11.00am</strong> · York Buildings, Trowbridge BA14 8PT</p>
{ILLUSTRATIVE}
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">See what's on</a></p>
</div>"""

TIMES_LATER = f"""<div class="box">
<span class="label">SERVICE TIMES</span>
<p>Sundays 9.00am and 11.00am · Wednesdays 10.00am</p>
<p>York Buildings, Trowbridge BA14 8PT</p>
{ILLUSTRATIVE}
</div>"""


def _hero_times_first() -> str:
    return TIMES_HERO


def _hero_then_times() -> str:
    return img("Hero: photograph of this congregation") + TIMES_LATER


def _times_bar() -> str:
    return """<div class="box solid">
<span class="label">SERVICE TIMES BAR</span>
<p><strong>Sunday 9.00am</strong> · <strong>Sunday 11.00am</strong> ·
<strong>Wednesday 10.00am</strong> · <a href="/plan-your-visit/">Plan your visit</a></p>
</div>"""


# ------------------------------------------------------------------ options ---
# (slug, label, banner note, evidence key, nav, cta, body, rationale)
def _times_later_box() -> str:
    return TIMES_LATER


def _pretty(slug: str) -> str:
    """Readable heading from a slug.

    str.title() mangles apostrophes and short words, so small words stay lower
    case unless they open the heading.
    """
    small = {"and", "of", "the", "on", "a", "in"}
    words = slug.strip("/").split("/")[-1].replace("-", " ").split()
    if not words:
        return "Page"
    return " ".join(
        w if (i and w.lower() in small) else w.capitalize()
        for i, w in enumerate(words)
    )


OPTIONS = [
    (
        "option-1",
        "Times first",
        "Service times in the hero. Codex 7/10: strong pattern, needs church clarity.",
        "measured",
        NAV_5,
        ("Plan your visit", "/plan-your-visit/"),
        box("HERO — THREE CHURCHES, ONE PARISH", """<h1>Come and see what Sunday is like</h1>
<p><strong>St Thomas'</strong> York Buildings: 9.00am and 11.00am</p>
<p><strong>Holy Trinity</strong> town centre: family-focused, contemporary</p>
<p><strong>St John's</strong> West Ashton: all-age worship, community hub</p>
{ILLUSTRATIVE}
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">See what's on</a></p>""")
        + box("WHAT'S ON THIS WEEK", cards([
            ("Messy Church", "Half-term, 4.00pm to 6.00pm. No booking.", "/families/messy-church/", "See the session"),
            ("Midweek lunch", "Wednesdays 12.30pm. All welcome.", "/community/midweek-lunch/", "Find out more"),
        ])) + ILLUSTRATIVE
        + box("NEW HERE?", """<p>Never been? Come on a Sunday. No dress code, no
pressure. Someone will greet you. Step-free access at St Thomas'. Hearing loop
at all three. Children very welcome — you will see families with babies to
teenagers.</p>
<p><a class="btn" href="/im-new/">I'm new here</a></p>""")
        + box("FAMILIES", "<p>Children and families sit in the top menu, second "
                           "from the right. Within short menus, families in the "
                           "menu is associated with a 12 point higher score on "
                           "41 sites. An earlier figure of 27 points was "
                           "circular and has been corrected.</p>")
        + img("Photograph of the congregation"),
        "Codex 7/10: times-first pattern scores well but needs church choice "
        "and newcomer help. Two of six audited winners show times above the "
        "fold. Layer 2 scored this pattern highest at 102 of 110.",
    ),
    (
        "option-2",
        "Newcomer first",
        "Plan your visit is the primary action everywhere. Codex 9/10.",
        "measured",
        NAV_5,
        ("I'm new here", "/im-new/"),
        box("HERO", """<h1>New here? Start here.</h1>
<p>Three churches, one parish. What to expect, where to park, and who to say hello to.</p>
<p><a class="btn" href="/im-new/">I'm new here</a>
<a class="btn" href="/worship/">Sunday times</a></p>""")  + box("CHOOSE YOUR CHURCH", cards([
            ("St Thomas'", "York Buildings. Traditional worship, 9.00am and 11.00am.", "/churches/st-thomas/", "Times and access"),
            ("Holy Trinity", "Trowbridge town centre. Family-focused, contemporary style.", "/churches/holy-trinity/", "Times and access"),
            ("St John's", "West Ashton. Community hub, all-age worship.", "/churches/st-johns/", "Times and access"),
        ])) + ILLUSTRATIVE + box("WHAT TO EXPECT", """<p>Arrive any time. Someone will greet you. No dress code, no pressure to
participate. Children welcome — you will see families with babies to teenagers.
Step-free access at St Thomas'. Hearing loop at all three churches. Toilets
available. Coffee and chat after the 11.00am service.</p>""") + box("ACCESS AND NEEDS", """<p>Step-free access with ramp at St Thomas' entrance. Accessible toilet.
Wheelchair seating. Large-print service sheets. Hearing loop at all three
churches. If you need anything to make your visit easier, email or call and we
will arrange it.</p>""") + box("CHILDREN AND FAMILIES", """<p>Baby and toddler group every Monday morning at Holy Trinity. Messy Church
half-term. under-5s and school-age activities. Children's talks during
services. If you come with children, you are exactly who we want to see.</p>""")  + _times_later_box()  + box("THREE WAYS IN", cards([
            ("I'm new", "What Sunday looks like, what to expect.", "/im-new/", "Start here"),
            ("With children", "Under-5s, school age, baby group.", "/families/", "See what's on"),
            ("Visiting", "In Trowbridge for a day or longer.", "/plan-your-visit/", "Plan a visit"),
        ])) + ILLUSTRATIVE + """
""",
        "Codex 9/10: targets the biggest gap the research found. All Saints "
        "Peckham puts Plan A Visit first. Substantive CTAs correlate with "
        "+24 points across the corpus. Winners carry a median of 5 against 2 "
        "elsewhere. Added: church choice, what to expect, access details, "
        "children info.",
    ),
    (
        "option-3",
        "Families in the menu",
        "Families at top level, against the winner pattern.",
        "mixed",
        NAV_5,
        ("Family Sunday", "/families/"),
        box("HERO", """<h1>A church for the whole family</h1>
<p>Sunday 9.00am and 11.00am. Messy Church half-term.</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/families/">Children and families</a>
<a class="btn" href="/worship/">Sunday times</a></p>""")  + _times_later_box()  + box("WHY THIS DIFFERS FROM THE WINNERS", """<p>Only 2 of 19 tournament
winners put families in the top menu. That is a reason to think, not a reason
to ignore.</p><p>Across the whole corpus, families in the menu is associated
with 20 more points on the collector's own score. Removing the criterion that
counts it leaves a 5 point gap. Within short menus, 12 points, on 41 sites.</p>
<p>That is a real but small association. It does not prove that putting
families in the menu causes anything. The parish should decide this on what it
believes, not on this number.</p>""") + """
""",
        "The one option that goes against the winner pattern on purpose. The "
        "contradiction is documented in redesign/06-tournament-evidence.md.",
    ),
    (
        "option-4",
        "Four items",
        "A short menu. The specific number four is my choice, not a finding.",
        "mixed",
        NAV_4,
        ("What's on", "/whats-on/"),
        box("HERO", """<h1>St Thomas' Trowbridge</h1>
<p>Sunday 9.00am and 11.00am · York Buildings</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/whats-on/">What's on</a>
<a class="btn" href="/plan-your-visit/">Plan your visit</a></p>""")  + _times_later_box()  + box("EVERYTHING ELSE", """<p>Four menu items. Life events, community and
giving live one level down. The corpus shows winners put few items in the top
row and push depth into dropdowns: 17 of 30 have deep dropdowns.</p>
<p>Safeguarding sits in the footer and the utility bar, as it does on 36.8% of
winners. It is a requirement, not a differentiator.</p>""") + """
""",
        "Short menus are associated with winners at 66.7% against 25.5%, but "
        "that is association, not causation, and the tournament's own nav rule "
        "rewards short menus. No measured evidence establishes four as a "
        "threshold. JUDGEMENT on the number, MEASURED on the direction.",
    ),
    (
        "option-5",
        "Plain labels",
        "No catchy names. Codex 8/10: direct user evidence, weak sample.",
        "measured",
        NAV_PLAIN,
        ("Sunday times", "/worship/"),
        box("HERO", """<h1>St Thomas' Trowbridge</h1>
<p>Three churches, one parish. Sunday 9.00am and 11.00am at St Thomas',
York Buildings.</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/worship/">Sunday times</a>
<a class="btn" href="/plan-your-visit/">Plan your visit</a></p>""")  + box("THE THREE CHURCHES", cards([
            ("St Thomas'", "York Buildings, BA14 8PT. Traditional worship.", "/churches/st-thomas/", "Times"),
            ("Holy Trinity", "Town centre. Family-focused, contemporary.", "/churches/holy-trinity/", "Times"),
            ("St John's", "West Ashton. Community hub, all-age worship.", "/churches/st-johns/", "Times"),
        ])) + _times_later_box()  + box("WHY THESE WORDS", """<p>The 2017 survey judged "Connect with God"
unclear. Plain words won. Two respondents asked for wide drop-downs.</p>
<p>This is the only direct user evidence the parish has. It is 19 replies, 4 of
them from people under 65, so it says little about younger visitors. Codex
notes: weak evidence for today's diverse audience. The principle — plain words
over church jargon — still holds, but the sample is thin.</p>""") + """
""",
        "Codex 8/10: follows the only direct user research. St Helen's "
        "Bishopsgate uses Sunday and Midweek rather than Worship and Services. "
        "The 2017 survey is 19 replies, 4 under 65 — weak for younger visitors, "
        "but the plain-labels principle is sound.",
    ),
    (
        "option-6",
        "What's on leads",
        "Events first. The most common winner pattern.",
        "measured",
        NAV_5,
        ("See the calendar", "/whats-on/"),
        "<h1>What's on at St Thomas'</h1>" + ILLUSTRATIVE
        + box("WHAT'S ON", cards([
            ("This Sunday", "9.00am and 11.00am, York Buildings.", "/worship/", "Times"),
            ("Messy Church", "Half-term Friday, 4.00pm.", "/families/messy-church/", "Book a place"),
            ("Midweek lunch", "Wednesdays 12.30pm.", "/community/midweek-lunch/", "Come along"),
        ])) + ILLUSTRATIVE  + _times_later_box()  + box("WHY EVENTS LEAD", """<p>15 of 19 winners put what's on, events or a
calendar at the top level, the most common pattern of any. 90% of winners show
dated content against 81% elsewhere.</p>""") + """
""",
        "The single most common pattern among winners. It signals a parish "
        "that is alive this week rather than an archive.",
    ),
    (
        "option-7",
        "Six items, full depth",
        "NOT FOR BOARD CONSIDERATION. No measured evidence. Codex scored 5/10. "
        "Retained as a counterweight only.",
        "judgement",
        NAV_6,
        ("Get involved", "/community/"),
        box("HERO", """<h1>St Thomas' Trowbridge</h1>
<p>Sunday 9.00am and 11.00am · York Buildings</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a></p>""")  + _times_later_box()  + box("THE CASE FOR SIX", """<p>Community is a real part of this parish and
hiding it costs visitors. Six items is still half the corpus median of 14.</p>
<p>No measured evidence supports this over option 4. It is included so the
board can weigh community visibility against menu length, which is a genuine
trade-off rather than a right answer.</p>
<p><strong>Codex recommendation:</strong> remove this option from board
consideration. It scores 5/10 and has no supporting evidence. The board should
focus on options 1, 2, and a merged 4+5 menu direction instead.</p>""") + """
""",
        "Codex 5/10: no measured evidence. NOT FOR BOARD CONSIDERATION. "
        "Retained as a counterweight to option 4 only.",
    ),
    (
        "option-8",
        "Give is quiet",
        "Donation visible, never first.",
        "measured",
        NAV_5,
        ("Plan your visit", "/plan-your-visit/"),
        box("HERO", """<h1>Come and see</h1>
<p>Sunday 9.00am and 11.00am · York Buildings</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">What's on</a></p>""")  + _times_later_box()  + box("GIVING", """<p>A donate link sits in the utility bar and the
footer. It is not a hero button. Only 21.1% of winners put giving at the top
level, and layer 2 scored a persistent donation CTA at 24 of 110.</p>
<p>The parish needs the income. A newcomer who meets a donate button first has
been told the parish wants money before it has said hello.</p>""") + """
""",
        "Layer 2 scored persistent donation CTAs second to last. Measured: "
        "only 4 of 19 winners put giving in the top menu.",
    ),
    (
        "option-9",
        "Live and online",
        "Online worship carries equal weight to in-person.",
        "measured",
        NAV_5,
        ("Watch online", "/watch/"),
        box("HERO", """<h1>Join us, wherever you are</h1>
<p>Sunday 9.00am live online and in church · 11.00am in church</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/watch/">Watch Sunday</a>
<a class="btn" href="/plan-your-visit/">Plan a visit</a></p>""")  + box("LIVE MEDIA", """<p>Only 11.7% of the corpus and 10% of winners carry
live media. St Nicolas Cranleigh, the second-ranked winner, leads with an
Online Worship button.</p>
<p>For a parish with a hospital, care homes and service families nearby, this
reaches people the building cannot.</p>""") + """
""",
        "St Nicolas Cranleigh ranks 2nd and leads with Online Worship. Live "
        "media is rare in the corpus, which is an opportunity rather than a "
        "requirement.",
    ),
    (
        "option-10",
        "Search and depth",
        "Short menu, deep dropdowns, search in the header.",
        "measured",
        NAV_4,
        ("Plan your visit", "/plan-your-visit/"),
        box("HERO", """<h1>St Thomas' Trowbridge</h1>
<p>Sunday 9.00am and 11.00am</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a></p>""")  + _times_later_box()  + box("THE DEPTH PATTERN", """<p>Four top-level items, each with a wide
dropdown. 17 of 30 winners work this way: few items on top, real depth behind
them.</p><p>Search is in the utility bar because 46.7% of winners expose it
against 30.2% elsewhere. It serves the visitor who already knows what they
came for.</p>""") + """
""",
        "The corrected reading of the menu finding. Winners are not simpler, "
        "they hide depth. Wide dropdowns were also requested in 2017.",
    ),
    (
        "option-11",
        "Photographs lead",
        "Real photographs of this congregation carry the page. Layer 2: 30.5 pts. Codex 6.5/10.",
        "measured",
        NAV_5,
        ("Plan your visit", "/plan-your-visit/"),
        box("HERO", """<h1>St Thomas' Trowbridge</h1>
<p>Three churches, one parish. Sunday 9.00am and 11.00am at St Thomas', York Buildings.</p>
""" + ILLUSTRATIVE + """
<p><a class="btn" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">What's on</a></p>""")
        + img("Hero: wide photograph of this congregation at worship, full width, 16:9 crop", tall=True)
        + box("THE PARISH IN PICTURES", """<p>Top-scoring sites carry 8–21 images.
        The corpus average is well below that. A parish that shows its actual
        faces, its actual buildings, its actual community, looks alive in a way
        that stock photographs never do.</p>
        <p>This option puts photographs first: hero image, congregation strip,
        church exteriors, community events, children and family life. Text
        supports the images, not the other way round. Target: 9–14 images per
        homepage, matching the top quartile of the corpus.</p>""")
        + img("Photograph: congregation at worship, wide strip", tall=False)
        + img("Photograph: St Thomas' church, York Buildings, exterior")
        + img("Photograph: Holy Trinity, town centre, exterior")
        + img("Photograph: St John's, West Ashton, exterior")
        + img("Photograph: messy church, half-term session")
        + img("Photograph: midweek lunch, community event")
        + img("Photograph: parent and toddler group, Holy Trinity")
        + img("Photograph: children's activity, all-age worship")
        + _times_later_box()
        + box("PHOTO CONSENT AND SELECTION", """<p>Every photograph on this site
        follows a consent rule. Children and young people: covered by Martin's
        consent forms already collected. Adults: ask case by case, never assume.
        The church office maintains a register of who has consented to what.
        Before any photo goes on the website, it is checked against that
        register. No photo without consent. No exceptions.</p>
        <p>This is not a footnote. It is a content selection rule that governs
        every image on the site. The board should confirm this approach.</p>""")
        + box("WHY PHOTOGRAPHS MATTER", """<p>Layer 2 scored "real photographs of
        this congregation" at 30.5 of 110 points. That is 12th of 12 patterns —
        low, but the top-scoring sites in the corpus all carry 8–21 images.
        The pattern is not about one hero image. It is about a site that looks
        like it belongs to real people in a real place.</p>
        <p>A video montage was also proposed (redesign/09), but photographs are
        cheaper to produce and update. Video can be added later.</p>""")
        + ILLUSTRATIVE,
        "Top 20 scored sites carry 8–21 images. Layer 2 scored this pattern at "
        "30.5 pts. No current option shows a photo-heavy layout. This one does, "
        "with 9 image slots and a visible consent rule.",
    ),
]


def build(root: str) -> int:
    """Write all ten option trees. Returns the page count."""
    written = 0
    for slug, label, note, ev_key, nav, cta, body, rationale in OPTIONS:
        out_dir = os.path.join(root, slug)
        os.makedirs(out_dir, exist_ok=True)
        ev = EVIDENCE[ev_key]
        banner = f"{note} <em>{ev}</em>"
        links = [
            (f"Option {i+1}", f"/option-{i+1}/", i + 1 == int(slug.split("-")[1]))
            for i in range(10)
        ]
        links.insert(0, ("Index", "/", False))
        # The rationale is the evidence trail, so it ships on the page.
        full_body = body + f"""
{box("WHY THIS OPTION EXISTS", f"<p>{rationale}</p>")}
"""
        html = page(
            option=label,
            title=label,
            slug="/",
            nav=nav,
            utility=UTILITY,
            cta=cta,
            body=full_body,
            option_links=links,
            banner_note=banner,
            base=slug,
        )
        with open(os.path.join(out_dir, "index.html"), "w") as fh:
            fh.write(html)
        written += 1
        # Every href the page links to needs a real page, or the nav 404s.
        # page() prefixes every href with base, so the files on disk live at
        # <tree>/<href>. Collecting the rendered HTML instead would double the
        # prefix and produce /option-1/option-1/search/.
        for href in _hrefs(body, nav, cta):
            _stub(out_dir, href, label, nav, cta)
            written += 1
    return written


def _hrefs(body: str, nav, cta) -> list[str]:
    """Every root-absolute href in the body and the navigation."""
    found = set(re.findall(r'href="(/[^"#]*)"', body))
    found.update(h for _, h in nav)
    if cta:
        found.add(cta[1])
    found.update(h for _, h in UTILITY)
    found.update([
        "/safeguarding/", "/privacy/", "/accessibility/", "/contact/", "/give/",
        "/search/",
    ])
    found.discard("")
    return sorted(found)


def _stub(out_dir: str, href: str, label: str, nav, cta) -> None:
    """Write a placeholder page so no link 404s.

    `href` is unprefixed, as authored. The file goes at <tree>/<href>, which is
    where page(base=...) will render the link to.

    nav and cta come from the option, not from a fixed default. A stub that
    links to a CTA the tree does not define produces a dead link of its own.
    """
    base = os.path.basename(out_dir)
    path = os.path.join(out_dir, href.strip("/"), "index.html")
    if os.path.exists(path):
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # The slug is relative to the tree root, so page() re-adds the prefix.
    slug = "/" + href.strip("/")
    title = _pretty(slug)
    body = f"<h1>{title}</h1>" + box(
        "PLACEHOLDER",
        "<p>This page exists so the navigation resolves. Its layout is not "
        "part of this option.</p>",
    )
    links = [("Index", "/", False)] + [
        (f"Option {i+1}", f"/option-{i+1}/", False) for i in range(10)
    ]
    html = page(
        option=label,
        title=title,
        slug=slug,
        nav=nav,
        utility=UTILITY,
        cta=cta,
        body=body,
        option_links=links,
        banner_note="Placeholder page inside this option.",
        # out_dir is already mockup/option-1. Prefixing again gave
        # /option-option-1/ and every link on the page 404d.
        base=base,
    )
    with open(path, "w") as fh:
        fh.write(html)


def main() -> None:
    root = HERE
    n = build(root)
    print(f"wrote {n} pages across {len(OPTIONS)} options")


if __name__ == "__main__":
    main()