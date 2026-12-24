#!/usr/bin/env python3
"""Write the three wireframe site trees into mockup/.

Run:  python3 generate.py

Creates mockup/option-a/, mockup/option-b/, mockup/option-c/, each a complete
static site with working internal navigation, plus a shared index at
mockup/index.html that links the three for the boardroom.
"""

from __future__ import annotations

import os
import shutil

from build import CSS, box, cards, img, page

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

OPTIONS = {
    "a": ("Option A", "Incremental: the eight-item menu from redesign/03"),
    "b": ("Option B", "Radical rethink: four questions, not church structure"),
    "c": ("Option C", "Task-first: no menu above the fold, two questions"),
}

UTILITY = [
    # Give sits in the header of A and B on every page, not only the footer.
    ("Give", "/give/"),
    ("Weekly News", "/news/"),
    ("Contact", "/contact/"),
    ("Search", "/search/"),
    ("01225 777331", "/contact/"),
]

FOOTER_PAGES = {
    "safeguarding": ("Safeguarding", "/safeguarding/"),
    "privacy": ("Privacy notice", "/privacy/"),
    "accessibility": ("Accessibility", "/accessibility/"),
}


def option_links(current: str) -> list[tuple[str, str, bool]]:
    # Root-absolute: these pages are served from the project root and from
    # subdirectories, so a relative ../ would break on the homepage. The banner
    # labels the current option, so skip it rather than linking to itself.
    return [
        (f"Option {k.upper()}", f"/option-{k}/", k == current) for k in "abc"
    ]


def banner_links(current: str) -> list[tuple[str, str, bool]]:
    """Same as option_links, but without the entry for the option you are on."""
    return [(t, h, c) for t, h, c in option_links(current) if not c]


# --------------------------------------------------------------------------
# Option A: incremental, eight items, faithful to redesign/03
# --------------------------------------------------------------------------

A_NAV = [
    ("Plan Your Visit", "/plan-your-visit/"),
    ("Families", "/families/"),
    ("Kids and Youth", "/kids-and-youth/"),
    ("What's On", "/whats-on/"),
    ("Our Churches", "/our-churches/"),
    ("Groups and Care", "/groups-and-care/"),
    ("Weddings, Baptisms and Funerals", "/life-events/"),
    ("About Us", "/about/"),
]
A_CTA = ("Plan your visit", "/plan-your-visit/")

A_PAGES = {
    "": (
        "Home",
        """<div class="box"><span class="label">HERO</span>
<h1>Welcome to St Thomas' Trowbridge</h1>
<p>Join us on Sundays at 10.30am.</p>
<p><a class="btn primary" href="/plan-your-visit/">Plan your visit</a>
<a class="btn" href="/whats-on/">See what's on</a></div>
<p class="note">Photo of people, multigenerational, including children. Not the empty nave.</p>

<div class="box"><span class="label">REASSURANCE LINE</span>
<p><strong>About an hour and a half &middot; Coffee after &middot; Children welcome
&middot; Dress as you like</strong></p></div>

<div class="box"><span class="label">THIS SUNDAY CARD</span>
<h3>Sunday 14 December &middot; All Age Worship</h3>
<p>10.30am at St Thomas'. Children welcome throughout. Coffee and cake after.</p></div>

<div class="box"><span class="label">FAMILIES AND KIDS AND YOUTH STRIP</span>
"""
        + cards(
            [
                (
                    "Families",
                    "Parent and Toddlers on Mondays in term time, Messy Church, under-11s.",
                    "/families/",
                    "Families at St Thomas'",
                ),
                (
                    "Kids and Youth",
                    "Sunday groups for 11 to 18, Impax, holiday club.",
                    "/kids-and-youth/",
                    "Kids and Youth",
                ),
            ]
        )
        + """</div>

<div class="box"><span class="label">OUR FAMILY OF CHURCHES</span>
"""
        + cards(
            [
                ("St Thomas'", "York Buildings. Sundays 10.30am.", "/our-churches/st-thomas/", "St Thomas'"),
                ("St John's, West Ashton", "Sunday services and weekday groups.", "/our-churches/st-johns-west-ashton/", "St John's"),
                ("Holy Trinity", "Summer services. Parent and Toddlers every Monday.", "/our-churches/holy-trinity/", "Holy Trinity"),
            ],
            "three",
        )
        + """</div>

<div class="box"><span class="label">FACES AND QUOTES</span>
"""
        + cards(
            [
                ("Name and role", "One sentence about them.", "/about/team/", "Read more"),
                ("Name and role", "One sentence about them.", "/about/team/", "Read more"),
                ("Name and role", "One sentence about them.", "/about/team/", "Read more"),
            ],
            "three",
        )
        + """</div>
<p class="note">Photos only with consent.</p>

<div class="box"><span class="label">FOR REGULARS</span>
"""
        + cards(
            [
                ("This week's news", "Readable on the page, not a PDF link.", "/news/", "Read the Weekly News"),
                ("Watch online", "Livestream and past sermons.", "/watch/", "Watch and listen"),
            ]
        )
        + """</div>

<div class="box"><span class="label">VISION LINE</span>
<p><strong>Christ Focussed, Community Facing, Church Family</strong></p></div>

<div class="box"><span class="label">SAFEGUARDING LINE</span>
<p>Our Parish Safeguarding Officer is Martyn Whittock.
<a href="/safeguarding/">Read the policy and contacts</a>.</p></div>

<div class="box"><span class="label">SUPPORT THE CHURCH</span>
<h3>Give to St Thomas'</h3>
<p>One-off or regular giving, and what it pays for.</p>
<p><a class="btn" href="/give/">Give</a></p></div>

<div class="box"><span class="label">FIND US</span>
"""
        + cards(
            [
                (
                    "St Thomas Church",
                    "York Buildings, Trowbridge BA14 8PT<br>Office hours 9.30am to 1pm, Tuesday to Friday<br>01225 777331",
                    "/contact/",
                    "Contact us",
                ),
            ]
        )
        + img("Map placeholder")
        + "</div>",
    ),
    "plan-your-visit": (
        "Plan Your Visit",
        """<h1>Plan your visit</h1>
<p><strong>No pressure. Just see what it is like.</strong></p>

<div class="box"><span class="label">1. SUNDAY AT 10.30AM</span>
<p>What happens, how long it takes (about an hour and a half), refreshments after.</p></div>

<div class="box"><span class="label">2. CHILDREN</span>
"""
        + cards(
            [
                ("Under 11s", "Parent and Toddlers, Messy Church, Sunday groups.", "/families/", "Families"),
                ("11 to 18", "Sunday groups, Impax, holiday club.", "/kids-and-youth/", "Kids and Youth"),
            ]
        )
        + """<p>Babies and toddlers space. DBS and safeguarding explained.</p></div>

<div class="box"><span class="label">3. PRACTICAL</span>
<p>What to wear. What we ask of you: nothing. How we give.</p></div>

<div class="box"><span class="label">4. GETTING HERE</span>
<p>St Thomas Church, York Buildings, Trowbridge BA14 8PT. Parking: see the Weekly
News. Step-free access <em>to confirm</em>.</p>"""
        + img("Map placeholder")
        + "</div>",
    ),
    "families": (
        "Families",
        """<h1>Families</h1>
<p>For children under 11 and the adults who bring them.</p>""",
    ),
    "kids-and-youth": (
        "Kids and Youth",
        """<h1>Kids and Youth</h1>
<p>For 11 to 18-year-olds.</p>""",
    ),
    "whats-on": ("What's On", """<h1>What's On</h1><p>ChurchSuite calendar.</p>"""),
    "our-chures": ("", ""),
    "our-churches": (
        "Our Churches",
        """<h1>Our Churches</h1>""",
    ),
    "our-churches/st-thomas": (
        "St Thomas'",
        """<h1>St Thomas'</h1><p>York Buildings. Sundays 10.30am.</p>""",
    ),
    "our-churches/st-johns-west-ashton": (
        "St John's, West Ashton",
        """<h1>St John's, West Ashton</h1>""",
    ),
    "our-churches/holy-trinity": (
        "Holy Trinity",
        """<h1>Holy Trinity</h1><p>Summer services. Home of Parent and Toddlers.</p>""",
    ),
    "groups-and-care": (
        "Groups and Care",
        """<h1>Groups and Care</h1>""",
    ),
    "life-events": (
        "Weddings, Baptisms and Funerals",
        """<h1>Weddings, Baptisms and Funerals</h1>""",
    ),
    "about": ("About Us", """<h1>About Us</h1>"""),
    "contact": ("Contact", """<h1>Contact</h1>"""),
    "news": ("Weekly News", """<h1>St Thomas' Weekly News</h1>"""),
    "watch": ("Watch and Listen", """<h1>Watch and Listen</h1>"""),
    "give": ("Give", """<h1>Give</h1>"""),
    "safeguarding": ("Safeguarding", """<h1>Safeguarding</h1>"""),
    "privacy": ("Privacy notice", """<h1>Privacy notice</h1>"""),
    "accessibility": ("Accessibility", """<h1>Accessibility</h1>"""),
    "search": ("Search", """<h1>Search</h1>"""),
}


# --------------------------------------------------------------------------
# Option B: radical rethink. The menu answers four visitor questions.
# --------------------------------------------------------------------------

B_NAV = [
    ("I'm new here", "/im-new/"),
    ("Sunday", "/sunday/"),
    ("Family and under-18s", "/families/"),
    ("Already part of us", "/groups/"),
    ("Plan something", "/life-events/"),
]
B_CTA = ("Join us on a Sunday", "/im-new/#first-sunday")

B_PAGES = {
    "": (
        "Home",
        """<div class="box"><span class="label">HERO: ONE QUESTION, ONE ANSWER</span>
<h1>Never been? Join us on a Sunday.</h1>
<p>Sundays 10.30am, St Thomas', York Buildings. About an hour and a half.
Coffee after. Children welcome. Dress as you like.</p>
<p><a class="btn primary" href="/im-new/">I'm new here</a>
<a class="btn" href="/sunday/">What Sunday is like</a></p></div>
<p class="note">The homepage leads with the visitor's question, not the church's
history. This is the radical change: the current site opens with an archive of
who we are.</p>

<div class="box"><span class="label">FOUR DOORS</span>
<p>Four questions, four destinations. Nothing else competes above the fold.</p>
"""
        + cards(
            [
                ("I've never been", "What to expect, where to park, what we ask of you.", "/im-new/", "I'm new here"),
                ("I want to know what Sunday is like", "The service, the music, the length.", "/sunday/", "See Sunday"),
                ("I've got children", "Under 11s and 11 to 18s, separately.", "/families/", "Family and under-18s"),
                ("I'm already part of the church", "Groups, news, giving, watch online.", "/groups/", "Already part of us"),
            ],
            "two",  # four cards in two columns reads as 2x2, not 3+1
        )
        + """</div>

<div class="box"><span class="label">THIS SUNDAY</span>
<h3>Sunday 14 December &middot; All Age Worship</h3>
<p>10.30am at St Thomas'. Children welcome throughout.</p></div>

<div class="box"><span class="label">THREE CHURCHES, ONE PARISH</span>
"""
        + cards(
            [
                ("St Thomas'", "York Buildings. Sundays 10.30am.", "/churches/st-thomas/", "St Thomas'"),
                ("St John's, West Ashton", "Sunday services and weekday groups.", "/churches/st-johns-west-ashton/", "St John's"),
                ("Holy Trinity", "Summer services. Parent and Toddlers every Monday.", "/churches/holy-trinity/", "Holy Trinity"),
            ],
            "three",
        )
        + """</div>

<div class="box"><span class="label">PEOPLE</span>
"""
        + cards(
            [
                ("Name and role", "One sentence.", "/about/team/", "Meet the team"),
                ("Name and role", "One sentence.", "/about/team/", "Meet the team"),
                ("Name and role", "One sentence.", "/about/team/", "Meet the team"),
            ],
            "three",
        )
        + """</div>

<div class="box"><span class="label">SUPPORT THE CHURCH</span>
<h3>Give to St Thomas'</h3>
<p>One-off or regular giving, and what it pays for.</p>
<p><a class="btn" href="/give/">Give</a></p></div>""",
    ),
    "im-new": (
        "I'm new here",
        """<h1>I'm new here</h1>
<p><strong>No pressure. Just see what it is like.</strong></p>

<div class="box" id="first-sunday"><span class="label">FIRST SUNDAY: WHAT ACTUALLY HAPPENS</span>
<p>Arrive when you like, within the first ten minutes. Where to sit. Whether
children stay with you or go to their own group. How long it goes on for.</p></div>

<div class="box"><span class="label">THE QUESTIONS PEOPLE ACTUALLY ASK</span>
<div class="box"><h3>What do I wear?</h3><p>Whatever you have. Nobody is checking.</p></div>
<div class="box"><h3>Will I be expected to do anything?</h3><p>No. Sit and watch.</p></div>
<div class="box"><h3>What about my children?</h3><p>They stay with you or go to their own group, your choice.</p></div>
<div class="box"><h3>Where do I park?</h3><p>See the Weekly News for current parking.</p></div>
<div class="box"><h3>Is it accessible?</h3><p>Step-free access <em>to confirm</em>.</p></div>
</div>
<p class="note">Five questions, five boxes. The audit found /new-here/ has the
best content on the current site (4,900 characters) but presents it as one wall
of text.</p>

<div class="box"><span class="label">TALK TO SOMEONE FIRST</span>
<p>01225 777331, or <a href="/contact/">send a message</a>. There is no form to
fill in before you can visit.</p></div>""",
    ),
    "sunday": (
        "Sunday",
        """<h1>What Sunday is like</h1>""",
    ),
    "families": (
        "Family and under-18s",
        """<h1>Family and under-18s</h1>""",
    ),
    "groups": ("Already part of us", """<h1>Already part of us</h1>
<p><a class="btn" href="/give/">Give</a>
<a class="btn" href="/news/">Weekly News</a>
<a class="btn" href="/watch/">Watch online</a></p>"""),
    "life-events": ("Plan something", """<h1>Weddings, baptisms and funerals</h1>"""),
    "churches/st-thomas": ("St Thomas'", """<h1>St Thomas'</h1>"""),
    "churches/st-johns-west-ashton": ("St John's, West Ashton", """<h1>St John's</h1>"""),
    "churches/holy-trinity": ("Holy Trinity", """<h1>Holy Trinity</h1>"""),
    "contact": ("Contact", """<h1>Contact</h1>"""),
    "news": ("Weekly News", """<h1>Weekly News</h1>"""),
    "watch": ("Watch and Listen", """<h1>Watch and Listen</h1>"""),
    "give": ("Give", """<h1>Give</h1>"""),
    "about": ("About", """<h1>About</h1>"""),
    "safeguarding": ("Safeguarding", """<h1>Safeguarding</h1>"""),
    "privacy": ("Privacy notice", """<h1>Privacy notice</h1>"""),
    "accessibility": ("Accessibility", """<h1>Accessibility</h1>"""),
    "search": ("Search", """<h1>Search</h1>"""),
}


# --------------------------------------------------------------------------
# Option C: task-first. No menu above the fold.
# --------------------------------------------------------------------------

C_NAV = [
    ("Join us on a Sunday", "/first-visit/"),
    ("With children", "/children/"),
    ("Life events", "/life-events/"),
    ("About the parish", "/parish/"),
]
C_CTA = None

C_PAGES = {
    "": (
        "Home",
        """<div class="box solid"><span class="label">HOMEPAGE IS TWO QUESTIONS, NOT A MENU</span>
<h1>Are you new here, or already part of the church?</h1>
<p>Two large destinations. Everything else is one click away or in the footer.</p>
"""
        + cards(
            [
                ("This is my first visit", "Sunday 10.30am. What to expect, parking, children.", "/first-visit/", "Plan my visit"),
                ("I am already part of this", "Groups, news, giving, watch online, hire a room.", "/already/", "Continue"),
            ]
        )
        + """</div>
<p class="note">Radical in the other direction from Option B: rather than four
doors, two. The research found a median of 13 top-level menu items and 42% of
sites exceeding 15. This option tests whether two is workable.</p>

<div class="box"><span class="label">THIS SUNDAY</span>
<h3>Sunday 14 December &middot; All Age Worship, 10.30am, St Thomas'</h3></div>

<div class="box"><span class="label">QUICK LINKS, SMALL TYPE</span>
<p><a href="/children/">Children and young people</a> ·
<a href="/churches/">Our three churches</a> ·
<a href="/news/">Weekly News</a> ·
<a href="/give/">Give</a> ·
<a href="/watch/">Watch online</a> ·
<a href="/hire/">Hire a room</a> ·
<a href="/contact/">Contact</a></p></div>

<div class="box"><span class="label">FIND US</span>
<p>St Thomas Church, York Buildings, Trowbridge BA14 8PT.
01225 777331. Office 9.30am to 1pm, Tuesday to Friday.</p>"""
        + img("Map placeholder")
        + "</div>",
    ),
    "first-visit": ("Join us on a Sunday", """<h1>Join us on a Sunday</h1>"""),
    "already": ("Already part of this", """<h1>Already part of this</h1>"""),
    "children": ("Children and young people", """<h1>Children and young people</h1>"""),
    "life-events": ("Life events", """<h1>Weddings, baptisms and funerals</h1>"""),
    "parish": ("About the parish", """<h1>About the parish</h1>"""),
    "churches": ("Our churches", """<h1>Our three churches</h1>"""),
    "news": ("Weekly News", """<h1>Weekly News</h1>"""),
    "give": ("Give", """<h1>Give</h1>"""),
    "watch": ("Watch online", """<h1>Watch online</h1>"""),
    "hire": ("Hire a room", """<h1>Hire a room</h1>"""),
    "contact": ("Contact", """<h1>Contact</h1>"""),
    "safeguarding": ("Safeguarding", """<h1>Safeguarding</h1>"""),
    "privacy": ("Privacy notice", """<h1>Privacy notice</h1>"""),
    "accessibility": ("Accessibility", """<h1>Accessibility</h1>"""),
    "search": ("Search", """<h1>Search</h1>"""),
}


def utility_for(option: str) -> list[tuple[str, str]]:
    """Option C drops the utility bar: it has no menu to clutter."""
    if option == "c":
        return [("Contact", "/contact/"), ("Search", "/search/")]
    return UTILITY


PLACEHOLDER = """<h1>{title}</h1>
<div class="box"><span class="label">PLACEHOLDER</span>
<p>This page exists so the navigation resolves. Its layout follows the
page-layout templates, not from this set.</p></div>"""


def fill_gaps(root, pages, **kwargs) -> int:
    """Write a placeholder page for every href that has no page yet.

    Returns the number written. Called after the authored pages so it can see
    what they link to.
    """
    import re as _re

    have = set()
    for slug in pages:
        if slug:
            have.add("/" + slug.strip("/") + "/")
    have.add("/")

    links = set()
    for slug, (_title, body) in pages.items():
        links |= set(_re.findall(r'href="(/[^"#]*)"', body))
    for _label, href in kwargs["nav"]:
        links.add(href)
    for _t, href in kwargs["utility"]:
        links.add(href)
    if kwargs["cta"]:
        links.add(kwargs["cta"][1])

    base = "/" + kwargs["base"].strip("/") + "/"
    written = 0
    links = {l.split("#", 1)[0] for l in links}
    links.discard("")
    for href in sorted(links):
        # Strip the project prefix to get the slug this tree expects.
        target = href[len(base) :] if href.startswith(base) else href.lstrip("/")
        target = target.strip("/")
        if "/" + target + "/" in have or target == "":
            continue
        out_dir = os.path.join(root, target)
        os.makedirs(out_dir, exist_ok=True)
        title = target.replace("-", " ").replace("/", " / ").title()
        html = page(
            title=title,
            slug=target,
            body=PLACEHOLDER.format(title=title),
            **kwargs,
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        have.add("/" + target + "/")
        written += 1
    return written


def build_option(key: str) -> int:
    label, blurb = OPTIONS[key]
    nav = {"a": A_NAV, "b": B_NAV, "c": C_NAV}[key]
    cta = {"a": A_CTA, "b": B_CTA, "c": C_CTA}[key]
    pages = {"a": A_PAGES, "b": B_PAGES, "c": C_PAGES}[key]

    root = os.path.join(HERE, f"option-{key}")
    written = 0

    # Fonts are shared per project so each deploys standalone.
    font_dir = os.path.join(root, "fonts")
    os.makedirs(font_dir, exist_ok=True)
    for name in os.listdir(FONTS):
        shutil.copy2(os.path.join(FONTS, name), os.path.join(font_dir, name))

    for slug, (title, body) in pages.items():
        if not title:
            continue
        out_dir = os.path.join(root, slug) if slug else root
        os.makedirs(out_dir, exist_ok=True)
        html = page(
            option=label,
            title=title,
            slug=slug or "/",
            nav=nav,
            utility=utility_for(key),
            cta=cta,
            body=body,
            option_links=banner_links(key),
            banner_note=blurb,
            base=f"option-{key}",
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        written += 1

    # Any href the navigation or body points at must resolve, or every click
    # lands on a 404. Emit a placeholder page for the rest.
    written += fill_gaps(
        root,
        pages,
        option=label,
        nav=nav,
        utility=utility_for(key),
        cta=cta,
        option_links=banner_links(key),
        banner_note=blurb,
        base=f"option-{key}",
    )

    # _headers keeps noindex even if a page ever loses its meta tag.
    with open(os.path.join(root, "_headers"), "w", encoding="utf-8") as fh:
        fh.write(
            "/*\n"
            "  X-Robots-Tag: noindex, nofollow, noarchive, nosnippet\n"
            "  Cache-Control: no-store\n"
        )
    return written


INDEX = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>St Thomas' Trowbridge: three wireframe options</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
<h1>St Thomas' Trowbridge: three wireframe options</h1>
<p>Low fidelity. Placement, components and site architecture only. Not visual
design, and not a usability finding.</p>

<div class="box">
<span class="label">OPTION A</span>
<h2><a href="option-a/">Incremental: eight items</a></h2>
<p>The menu proposed in <code>redesign/03</code>, rebuilt with Families and Kids
and Youth as separate items. Plan Your Visit becomes a persistent header button.
Service time and address move into the utility bar.</p>
<p><strong>Menu:</strong> Plan Your Visit, Families, Kids and Youth, What's On,
Our Churches, Groups and Care, Weddings Baptisms and Funerals, About Us.</p>
</div>

<div class="box">
<span class="label">OPTION B</span>
<h2><a href="option-b/">Radical rethink: four questions</a></h2>
<p>The menu stops describing church structure and starts describing the four
questions a visitor arrives with. <em>I'm new here</em> replaces <em>Plan Your
Visit</em> as the label, because it names the visitor's state rather than the
church's content.</p>
<p><strong>Menu:</strong> I'm new here, Sunday, Family and under-18s, Already
part of us, Plan something.</p>
</div>

<div class="box">
<span class="label">OPTION C</span>
<h2><a href="option-c/">Task-first: two doors</a></h2>
<p>The homepage asks one question: are you new here, or already part of the church?
Two large destinations, everything else one click away. Tests whether two menu
items is workable when the market median is 13.</p>
<p><strong>Menu:</strong> Join us on a Sunday, With children, Life events, About
the parish.</p>
</div>

<div class="box">
<span class="label">WHAT THE RESEARCH SUPPORTS</span>
<p>Across 5,399 scored church websites: median menu is 13 top-level items; only
33% surface family content at all; only 40% carry any visit-related navigation;
26% of early-batch sites had no call to action on the homepage. Options B and C
are deliberate departures from that norm, which is the point of putting them in
front of the board.</p>
<p>Sources: <code>research/church-websites/01-website-research.md</code>,
<code>02-inspirational-sites.md</code>,
<code>03-tournament-winners.md</code>.</p>
</div>

<div class="box">
<span class="label">THIS SET IS HOMEPAGE AND NAVIGATION ONLY</span>
<p>A, B and C answer one question: what the homepage and the menu should be. The
subpages here are deliberately stubs.</p>
<p>For the page-layout templates — what a homepage, a section page and a subpage
actually look like structurally — see the <a href="/layout-1/">three layout
templates</a>, one per tournament winner.</p>
</div>

<div class="note">Every page in all three options carries
<code>noindex,nofollow</code> in its meta tags, a <code>X-Robots-Tag</code>
header, and a <code>_headers</code> file, so none of them can be indexed.</div>
</div>
</body>
</html>
"""


def main() -> int:
    total = 0
    for key in "abc":
        n = build_option(key)
        total += n
        print(f"option-{key}: {n} pages")

    print(f"{total} pages total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())