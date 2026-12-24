#!/usr/bin/env python3
"""Generate the three page-layout template options, one per tournament winner.

The A/B/C wireframes answer "what is the homepage and the navigation". This set
answers the other question: "what does a page actually look like, structurally"
— the templates for a homepage, a section page, a subpage and a contact page.

Each option takes its layout logic from one of the tournament's three finalists:

  Layout 1  Christ Church Mayfair  (tournament winner, 20/20)
            Six-item menu, "Families" and "Students" at the top level, people in
            the hero, two action-shaped CTAs.

  Layout 2  St Erkenwald's Barking (runner-up, 10/20)
            Persistent "Plan your visit" header button, service time and address
            in the utility bar on every page, reassurance line, live event card.

  Layout 3  Stanwix Parish         (third, 0/20)
            Eight-item menu, "Children and Youth" at the top level. Included
            because the tournament put it in the final three and the board may
            want to see what a structurally sound but unremarkable layout looks
            like beside the other two.

Every page is a placeholder: labelled blocks showing where components sit, not
real content and not visual design.

Run:  python3 generate_layouts.py
"""

from __future__ import annotations

import os
import re
import shutil

from build import CSS, _prefix_href, box, img, prefix

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

WINNERS = {
    "1": (
        "Layout 1",
        "Christ Church Mayfair — tournament winner",
        "Six-item menu. Families and Students at the top level. People in the "
        "hero. Two action-shaped CTAs.",
    ),
    "2": (
        "Layout 2",
        "St Erkenwald's Barking — tournament runner-up",
        "Persistent Plan your visit button. Service time and address in the "
        "utility bar on every page. Reassurance line. Live event card.",
    ),
    "3": (
        "Layout 3",
        "Stanwix Parish — third place",
        "Eight-item menu. Children and Youth at the top level. Structurally "
        "sound, less distinctive for a newcomer.",
    ),
}

# Navigation and utility bars per layout.
NAV = {
    "1": [
        ("About Us", "/about/"),
        ("Midweek", "/midweek/"),
        ("Families", "/families/"),
        ("Students", "/students/"),
        ("Music", "/music/"),
        ("Talks", "/talks/"),
    ],
    "2": [
        ("Sundays", "/sundays/"),
        ("What's On", "/whats-on/"),
        ("Kids and Youth", "/kids-and-youth/"),
        ("About", "/about/"),
        ("Contact", "/contact/"),
    ],
    "3": [
        ("About us", "/about/"),
        ("Our Team", "/our-team/"),
        ("Worship", "/worship/"),
        ("Children and Youth", "/children-and-youth/"),
        ("Connect", "/connect/"),
        ("Mission", "/mission/"),
        ("Giving", "/giving/"),
        ("Life Events", "/life-events/"),
    ],
}

UTILITY = {
    "1": [("Weekly News", "/news/"), ("Search", "/search/"), ("01225 777331", "/contact/")],
    "2": [
        ("Sundays 10:30am", "/sundays/"),
        ("Levett Road, Trowbridge", "/contact/"),
        ("Safeguarding", "/safeguarding/"),
        ("01225 777331", "/contact/"),
    ],
    "3": [("Weekly News", "/news/"), ("Search", "/search/"), ("01225 777331", "/contact/")],
}

CTA = {
    "1": None,
    "2": ("Plan your visit", "/plan-your-visit/"),
    "3": None,
}


def _is_current(href: str, here: str, exact: bool = False) -> bool:
    h = "/" + href.strip("/")
    c = "/" + here.strip("/")
    if h == "/":
        return c == "/"
    if exact:
        return c == h
    return c == h or c.startswith(h + "/")


def render(
    *,
    layout: str,
    banner_note: str,
    option_links: list[tuple[str, str, bool]],
    title: str,
    slug: str,
    nav: list[tuple[str, str]],
    utility: list[tuple[str, str]],
    cta: tuple[str, str] | None,
    body: str,
) -> str:
    here = "/" + slug.strip("/") + "/" if slug.strip("/") else "/"
    # nav hrefs are prefixed below, so compare against the prefixed location.
    here = f"/layout-{layout}" + ("/" if here == "/" else here)
    # Each layout is served from /layout-N/, but the page definitions list hrefs
    # from the root. Rewrite them, or every nav click 404s.
    base = f"layout-{layout}"
    # Home first, as best practice. It is the tree root, which every page sits
    # under, so it must match exactly or it would highlight everywhere.
    nav = [("Home", "/")] + list(nav)
    home = _prefix_href("/", base)
    nav = prefix(nav, base)
    utility = prefix(utility, base)
    if cta:
        cta = (cta[0], _prefix_href(cta[1], base))
    body = re.sub(
        r'href="(\/(?!\/)[^"]*)"',
        lambda m: f'href="{prefix([m.group(1)], base)[0]}"',
        body,
    )
    nav_html = "\n".join(
        f'      <li><a href="{href}"'
        f'{" class=\"active\"" if _is_current(href, here, exact=(href == home)) else ""}'
        f'>{label}</a></li>'
        for label, href in nav
    )
    cta_html = (
        f'\n      <li><a class="cta" href="{cta[1]}">{cta[0]}</a></li>' if cta else ""
    )
    utility_html = " · ".join(f'<a href="{h}">{t}</a>' for t, h in utility)
    links_html = " ".join(
        f'<a href="{h}">{t}</a>' for t, h, _ in option_links if not _
    )

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | St Thomas' Trowbridge layout template (low fidelity)</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>{CSS}</style>
</head>
<body>
<div class="option-banner">
  <strong>{WINNERS[layout][0]}</strong>
  <span>{banner_note}</span>
  <span style="margin-left:auto">{links_html}</span>
</div>
<header class="site">
  <div class="bar">
    <a class="logo" href="{home}">St Thomas' Trowbridge</a>
    <span>{utility_html}</span>
  </div>
  <nav class="main">
    <ul>
      {nav_html}{cta_html}
    </ul>
  </nav>
</header>
<div class="wrap">
  <p><span class="url">{here}</span></p>
{body}
</div>
<footer class="site">
  <p><strong>The Parochial Church Council of the Parish of St Thomas the Apostle, Trowbridge</strong><br>
  Registered charity number 1132916<br>
  St Thomas Church, York Buildings, Trowbridge BA14 8PT</p>
  <p><a href="/{base}/safeguarding/">Safeguarding</a> · <a href="/{base}/privacy/">Privacy</a> ·
  <a href="/{base}/accessibility/">Accessibility</a> · <a href="/{base}/contact/">Contact</a> ·
  <a href="/{base}/giving/">Give</a></p>
  <p>Low-fidelity layout template. Placement and structure only, not visual
  design. Not for indexing.</p>
</footer>
</body>
</html>
"""


def blk(label: str, inner: str, note: str | None = None) -> str:
    """A labelled placeholder block, with an optional annotation."""
    out = (
        f'<div class="box"><span class="label">{label}</span>{inner}</div>'
    )
    if note:
        out += f'<p class="note">{note}</p>'
    return out


# --------------------------------------------------------------------------
# Layout 1: Christ Church Mayfair
# --------------------------------------------------------------------------

L1_HOME = "\n".join(
    [
        blk(
            "HERO",
            """<h1>Welcome to St Thomas' Trowbridge</h1>
<p>Join us on Sundays at 10.30am.</p>
<p><a class="btn primary" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">See what's on</a></p>""",
            "Photo of people, multigenerational, including children. Not the empty "
            "nave. Mayfair's own hero heading uses an acronym (\"Welcome to CCM\") — "
            "do not copy that.",
        ),
        blk(
            "TWO CALLS TO ACTION",
            """<div class="cards two">
<div class="box"><h3>Find us</h3><p>Address, map, parking.</p><a class="btn" href="/contact/">Find Us</a></div>
<div class="box"><h3>Sunday services</h3><p>Times and what happens.</p><a class="btn" href="/sundays/">Sunday Services</a></div>
</div>""",
            "Both action-shaped. The market median is two CTAs and a quarter of "
            "early-batch sites had none.",
        ),
        blk(
            "FAMILIES CARD",
            """<h3>Families</h3>
<p>Parent and Toddlers on Mondays in term time, Messy Church, Sunday groups
for under-11s.</p>
<a class="btn" href="/families/">Families at St Thomas'</a>""",
            "\"Families\" as a top-level menu item. Only 33% of the 5,399 measured "
            "church websites surface family content in the menu at all.",
        ),
        blk(
            "STUDENTS CARD",
            """<h3>Students</h3>
<p>18 to 25-year-olds. Impax, Sunday group, who to talk to.</p>
<a class="btn" href="/students/">Students</a>""",
            "Mayfair lists Students separately, on the reasoning that 18 to 25-year-olds "
            "do not think of themselves as either a family or a child. St Thomas' also "
            "serves this group through Kids and Youth.",
        ),
        blk(
            "PEOPLE",
            """<div class="cards three">
"""
            + "".join(
                f'<div class="box">{img("Consented photo")}<h3>Name and role</h3>'
                f'<p>One sentence about them.</p></div>'
                for _ in range(3)
            )
            + """</div>""",
            "Photos only with consent. The audit found the current banners do not "
            "represent the church.",
        ),
        blk(
            "VISION LINE",
            """<p><strong>Christ Focussed, Community Facing, Church Family</strong></p>""",
            None,
        ),
    ]
)

L1_SECTION = "\n".join(
    [
        blk(
            "PAGE HEADER",
            """<h1>Section name</h1>
<p>One sentence saying what this section is for.</p>""",
            None,
        ),
        blk(
            "SUBSECTION LIST",
            """<div class="box"><h3>First thing in this section</h3><p>Two lines of description.</p><a class="btn" href="#">Read more</a></div>
<div class="box"><h3>Second thing</h3><p>Two lines of description.</p><a class="btn" href="#">Read more</a></div>
<div class="box"><h3>Third thing</h3><p>Two lines of description.</p><a class="btn" href="#">Read more</a></div>""",
            "A section page lists what is under it. It is not a wall of prose.",
        ),
        blk(
            "RELATED",
            """<p>Also of interest: <a href="#">one related page</a>,
<a href="#">another</a>.</p>""",
            None,
        ),
    ]
)

L1_SUBPAGE = "\n".join(
    [
        blk(
            "BREADCRUMB AND TITLE",
            """<p><a href="/">Home</a> &rsaquo; <a href="#">Section</a> &rsaquo; This page</p>
<h1>Page title</h1>""",
            None,
        ),
        blk(
            "BODY",
            """<p>Two or three short paragraphs. Plain words, short sentences.</p>
<p>A list, if the content is a list:</p>
<ul><li>First point</li><li>Second point</li><li>Third point</li></ul>""",
            None,
        ),
        blk(
            "CONTACT CARD",
            """<div class="box"><h3>Questions about this?</h3>
<p>01225 777331, or <a href="/contact/">send a message</a>.</p></div>""",
            "Every subpage ends with one way to reach a person.",
        ),
    ]
)

# --------------------------------------------------------------------------
# Layout 2: St Erkenwald's Barking
# --------------------------------------------------------------------------

L2_HOME = "\n".join(
    [
        blk(
            "HERO, WITH THE REASSURANCE LINE ATTACHED",
            """<h1>Welcome home, Trowbridge.</h1>
<p>A church family on York Buildings. Join us this Sunday at 10.30am.
Dress as you like.</p>
<p><a class="btn primary" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/sundays/">What happens on a Sunday?</a></p>
<p><strong>About an hour and a half &middot; Coffee after &middot; Everyone welcome
&middot; Dress as you like</strong></p>""",
            "Four concrete reassurances in one line. St Erkenwald's version is "
            "\"About 2 hours · Coffee after · Everyone welcome · 20+ nationalities\". "
            "Specificity beats \"all are welcome\".",
        ),
        blk(
            "LIVE EVENT CARD",
            """<div class="box solid">
<h3>This Sunday &middot; 14 December</h3>
<p>All Age Worship, 10.30am at St Thomas'.</p>
<p><em>Starts in 2 days</em></p>
<a class="btn" href="/whats-on/">See all events</a>
</div>""",
            "Freshness without manual updating. ChurchSuite already supplies the "
            "calendar, so this is an integration, not new content work.",
        ),
        blk(
            "FIRST SUNDAY, PLAINLY",
            """<h2>No pressure. Just see what it is like.</h2>
<div class="cards two">
<div class="box"><h3>What happens</h3><p>The service, in order, with timings.</p></div>
<div class="box"><h3>What to expect</h3><p>Where to sit, whether children stay, how long.</p></div>
</div>""",
            "The best newcomer line in the tournament field. It removes the anxiety "
            "a first-time visitor actually has.",
        ),
        blk(
            "PEOPLE",
            """<div class="cards three">
"""
            + "".join(
                f'<div class="box">{img("Consented photo")}<h3>Name and role</h3>'
                f'<p>One sentence.</p></div>'
                for _ in range(3)
            )
            + """</div>""",
            None,
        ),
    ]
)

L2_SECTION = "\n".join(
    [
        blk(
            "PAGE HEADER, WITH SERVICE TIME REPEATED",
            """<h1>Section name</h1>
<p>One sentence saying what this section is for.</p>
<p><strong>Sundays 10.30am &middot; St Thomas Church, York Buildings</strong></p>""",
            "The utility bar carries the time on every page, so this repeat is "
            "belt and braces rather than the only place it appears.",
        ),
        blk(
            "SUBSECTION LIST",
            """<div class="box"><h3>First thing</h3><p>Two lines.</p><a class="btn" href="#">More details</a></div>
<div class="box"><h3>Second thing</h3><p>Two lines.</p><a class="btn" href="#">More details</a></div>""",
            None,
        ),
        blk(
            "TALK TO SOMEONE",
            """<div class="box"><h3>Prefer to ask?</h3>
<p>01225 777331. There is no form to fill in before you can visit.</p></div>""",
            None,
        ),
    ]
)

L2_SUBPAGE = "\n".join(
    [
        blk(
            "BREADCRUMB AND TITLE",
            """<p><a href="/">Home</a> &rsaquo; <a href="#">Section</a> &rsaquo; This page</p>
<h1>Page title</h1>""",
            None,
        ),
        blk(
            "THE ANSWER FIRST",
            """<p><strong>One sentence answering the question this page exists for.</strong></p>
<p>Then the detail, in short paragraphs.</p>""",
            "St Erkenwald's leads with the answer rather than the build-up.",
        ),
        blk(
            "PRACTICAL DETAILS",
            """<div class="cards two">
<div class="box"><h3>When</h3><p>Dates and times.</p></div>
<div class="box"><h3>Where</h3><p>Address and access.</p></div>
</div>""",
            None,
        ),
        blk(
            "CONTACT CARD",
            """<div class="box"><h3>Questions?</h3><p>01225 777331 or
<a href="/contact/">send a message</a>.</p></div>""",
            None,
        ),
    ]
)

# --------------------------------------------------------------------------
# Layout 3: Stanwix Parish
# --------------------------------------------------------------------------

L3_HOME = "\n".join(
    [
        blk(
            "HERO",
            """<h1>Welcome to St Thomas' Trowbridge</h1>
<p>Sundays 10.30am at St Thomas', York Buildings.</p>
<p><a class="btn primary" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/worship/">What we believe</a></p>""",
            None,
        ),
        blk(
            "EIGHT WAYS IN",
            """<div class="cards two">
<div class="box"><h3>About us</h3><p>Who we are.</p><a class="btn" href="/about/">About us</a></div>
<div class="box"><h3>Our Team</h3><p>Who does what.</p><a class="btn" href="/our-team/">Our Team</a></div>
<div class="box"><h3>Worship</h3><p>Sunday and midweek.</p><a class="btn" href="/worship/">Worship</a></div>
<div class="box"><h3>Children and Youth</h3><p>Under-18s.</p><a class="btn" href="/children-and-youth/">Children and Youth</a></div>
</div>""",
            "Structurally sound: eight items, children at the top level. But it "
            "leads with \"About us\" and \"Our Team\", which is organisation by "
            "inside structure — the pattern the research identifies as the market's "
            "central failure.",
        ),
        blk(
            "NEWS AND EVENTS",
            """<div class="cards two">
<div class="box"><h3>Latest news</h3><p>Dated headlines.</p><a class="btn" href="/news/">See more</a></div>
<div class="box"><h3>What's on</h3><p>Events and dates for the weeks ahead.</p><a class="btn" href="/whats-on/">What's on</a></div>
</div>""",
            None,
        ),
        blk(
            "PEOPLE",
            """<div class="cards three">
"""
            + "".join(
                f'<div class="box">{img("Photo")}<h3>Name and role</h3>'
                f'<p>One sentence.</p></div>'
                for _ in range(3)
            )
            + """</div>""",
            None,
        ),
    ]
)

L3_SECTION = "\n".join(
    [
        blk(
            "PAGE HEADER",
            """<h1>Section name</h1>
<p>One sentence.</p>""",
            None,
        ),
        blk(
            "SUBSECTION LIST",
            """<div class="box"><h3>First thing</h3><p>Two lines.</p><a class="btn" href="#">More details</a></div>
<div class="box"><h3>Second thing</h3><p>Two lines.</p><a class="btn" href="#">More details</a></div>""",
            None,
        ),
    ]
)

L3_SUBPAGE = "\n".join(
    [
        blk(
            "BREADCRUMB AND TITLE",
            """<p><a href="/">Home</a> &rsaquo; <a href="#">Section</a> &rsaquo; This page</p>
<h1>Page title</h1>""",
            None,
        ),
        blk(
            "BODY",
            """<p>Two or three short paragraphs.</p>
<ul><li>First point</li><li>Second point</li></ul>""",
            None,
        ),
        blk(
            "CONTACT CARD",
            """<div class="box"><h3>Questions?</h3><p>01225 777331 or
<a href="/contact/">contact us</a>.</p></div>""",
            None,
        ),
    ]
)

# A page the menu points at but no template was written for. Show the layout's
# section template with the right heading, so every page in a layout tree shows
# the layout rather than an empty stub.
SECTION_BODY = {"1": L1_SECTION, "2": L2_SECTION, "3": L3_SECTION}

def _pretty(slug: str) -> str:
    """Readable heading from a slug, without str.title() mangling apostrophes."""
    small = {"and", "of", "the", "on"}
    words = slug.replace("/", " ").replace("-", " ").split()
    return " ".join(w if (i and w in small) else w.capitalize() for i, w in enumerate(words))


# Slug -> the label the menu uses for it, so a page is headed "What's On" and not
# "Whats On". Built from each layout's own navigation.
LABELS = {
    k: {href.strip("/"): label for label, href in NAV[k]} | {"whats-on": "What's On"}
    for k in NAV
}

TEMPLATES = {
    "1": {"": ("Home", L1_HOME), "about": ("About Us", L1_SECTION),
          "about/team": ("Our Team", L1_SUBPAGE)},
    "2": {"": ("Home", L2_HOME), "sundays": ("Sundays", L2_SECTION),
          "sundays/all-age": ("All Age Worship", L2_SUBPAGE)},
    "3": {"": ("Home", L3_HOME), "worship": ("Worship", L3_SECTION),
          "worship/sunday": ("Sunday Worship", L3_SUBPAGE)},
}

# Shared pages, so every layout has a contact and a footer page to navigate to.
SHARED = {
    "contact": (
        "Contact",
        """<h1>Contact</h1>
"""
        + blk(
            "CONTACT DETAILS AND FORM",
            """<div class="cards two">
<div class="box"><h3>St Thomas Church</h3><p>York Buildings, Trowbridge BA14 8PT<br>
01225 777331<br>Office hours 9.30am to 1pm, Tuesday to Friday</p></div>
<div class="box"><h3>Send a message</h3><p>Name, email, message. One form, one address.</p>
<p class="note">The audit found two giving URLs with identical content and two
contact URLs. One of each.</p></div>
</div>"""
            + img("Map placeholder"),
        ),
    ),
    "safeguarding": (
        "Safeguarding",
        """<h1>Safeguarding</h1>
"""
        + blk(
            "POLICY AND CONTACTS",
            """<p>Parish Safeguarding Officer: Martyn Whittock.<br>
Vulnerable adults: Gemma Mason.</p>
<p><a class="btn" href="#">Read the policy</a></p>""",
            "Not a menu item in any layout. 74% of the measured market puts it in "
            "the menu, and it is a compliance signal rather than a visitor one. "
            "Footer and the families pages carry it instead.",
        ),
    ),
}


def build(layout: str) -> int:
    label, winner, note = WINNERS[layout]
    root = os.path.join(HERE, f"layout-{layout}")
    os.makedirs(root, exist_ok=True)

    font_dir = os.path.join(root, "fonts")
    os.makedirs(font_dir, exist_ok=True)
    for name in os.listdir(FONTS):
        shutil.copy2(os.path.join(FONTS, name), os.path.join(font_dir, name))

    links = [(f"Layout {k}", f"/layout-{k}/", k == layout) for k in "123"]
    written = 0

    pages = dict(TEMPLATES[layout])
    pages.update(SHARED)

    for slug, (title, body) in pages.items():
        body = body.replace("Section name", title)
        out_dir = os.path.join(root, slug) if slug else root
        os.makedirs(out_dir, exist_ok=True)
        html = render(
            layout=layout,
            banner_note=f"{winner}. {note}",
            option_links=links,
            title=title,
            slug=slug,
            nav=NAV[layout],
            utility=UTILITY[layout],
            cta=CTA[layout],
            body=body,
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        written += 1

    # Every href the navigation or body points at must resolve, or the board
    # clicks through to a 404. Emit a placeholder for the rest.
    have = {"/" + s.strip("/") + "/" if s else "/" for s in pages}
    base = f"/layout-{layout}/"
    wanted = set()
    for _t, body in pages.values():
        wanted |= set(re.findall(r'href="(/[^"#]*)"', body))
    for _label, href in NAV[layout]:
        wanted.add(f"/layout-{layout}{href}")
    for _t, href in UTILITY[layout]:
        wanted.add(f"/layout-{layout}{href}")
    if CTA[layout]:
        wanted.add(f"/layout-{layout}{CTA[layout][1]}")
    # Footer and CTA links live in the template, not the page bodies, so
    # collect them too.
    for page_name in ("safeguarding", "privacy", "accessibility", "contact"):
        wanted.add(f"/layout-{layout}/{page_name}/")
    wanted.add(f"/layout-{layout}/giving/")
    for extra in ("plan-your-visit", "sundays", "whats-on", "midweek"):
        wanted.add(f"/layout-{layout}/{extra}/")

    for href in sorted(wanted):
        if not href.startswith(base):
            continue
        target = href[len(base) :].strip("/")
        if not target or "/" + target + "/" in have:
            continue
        out_dir = os.path.join(root, target)
        os.makedirs(out_dir, exist_ok=True)
        title = LABELS[layout].get(target) or _pretty(target)
        html = render(
            layout=layout,
            banner_note=f"{winner}. {note}",
            option_links=links,
            title=title,
            slug=target,
            nav=NAV[layout],
            utility=UTILITY[layout],
            cta=CTA[layout],
            body=SECTION_BODY[layout].replace("Section name", title),
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        have.add("/" + target + "/")
        written += 1

    with open(os.path.join(root, "_headers"), "w", encoding="utf-8") as fh:
        fh.write(
            "/*\n  X-Robots-Tag: noindex, nofollow, noarchive, nosnippet\n"
            "  Cache-Control: no-store\n"
        )
    return written


INDEX = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>St Thomas' Trowbridge: three page-layout templates</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
<h1>Three page-layout templates</h1>
<p>Low fidelity. Where components sit, and what the URL structure looks like.
Not visual design, and not a usability finding.</p>

<p>The <a href="/option-a/">A, B and C wireframes</a> answer a different question:
what the homepage and navigation should be. This set answers the other one: what
an actual page looks like structurally.</p>

<div class="box">
<span class="label">LAYOUT 1</span>
<h2><a href="layout-1/">Christ Church Mayfair</a> — tournament winner, 20 of 20</h2>
<p>Six-item menu, Families and Students at the top level, people in the hero, two
action-shaped CTAs. Templates for a homepage, a section page and a subpage.</p>
<p><strong>Pages:</strong> Home, About Us (section), Our Team (subpage), Contact,
Safeguarding.</p>
</div>

<div class="box">
<span class="label">LAYOUT 2</span>
<h2><a href="layout-2/">St Erkenwald's Barking</a> — runner-up, 10 of 20</h2>
<p>Persistent Plan your visit header button, service time and address in the
utility bar on every page, reassurance line, live event card with a countdown.</p>
<p><strong>Pages:</strong> Home, Sundays (section), All Age Worship (subpage),
Contact, Safeguarding.</p>
</div>

<div class="box">
<span class="label">LAYOUT 3</span>
<h2><a href="layout-3/">Stanwix Parish</a> — third place, 0 of 20</h2>
<p>Eight-item menu, Children and Youth at the top level. Included because the
tournament put it in the final three, and the board may want to see what a
structurally sound but unremarkable layout looks like beside the other two.</p>
<p><strong>Pages:</strong> Home, Worship (section), Sunday Worship (subpage),
Contact, Safeguarding.</p>
</div>

<div class="note">Every page carries <code>noindex,nofollow</code> in its meta
tags, so none of these can be indexed. Note that the newer Cloudflare Pages API
did not apply the <code>_headers</code> file, so the meta tags are what actually
carry the noindex.</div>

<p>Sources: <code>research/church-websites/03-tournament-winners.md</code>,
<code>01-website-research.md</code>.</p>
</div>
</body>
</html>
"""


def main() -> int:
    total = 0
    for layout in "123":
        n = build(layout)
        total += n
        print(f"layout-{layout}: {n} pages")

    print(f"{total} pages total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())