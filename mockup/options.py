#!/usr/bin/env python3
"""The three navigation options, as data.

Option A is the incremental proposal from redesign/03, rebuilt as eight items.
Option B is the radical rethink: the menu stops describing church structure and
starts describing the four questions a visitor actually arrives with.
Option C is task-first: two questions on the homepage, everything else one
click away, no menu at all above the fold.

Each option declares its own nav, its own page set and its own URL scheme, so
the boardroom can compare structure rather than styling.
"""

from __future__ import annotations

# Shared page bodies, keyed by a slug so the three options can reuse content
# while pointing at different URLs.

HOME_COMMON_BLOCKS = {
    "hero": (
        "HERO",
        """<h1>Welcome to St Thomas' Trowbridge</h1>
<p>Join us on Sundays at 10.30am. St Thomas', St John's West Ashton and Holy Trinity.</p>
<p><a class="btn primary" href="{visit}">Plan your visit</a>
<a class="btn" href="{whats_on}">See what's on</a></p>""",
        "Photo of people, multigenerational, including children. Not the empty nave.",
    ),
    "reassurance": (
        "REASSURANCE LINE",
        """<p><strong>About an hour and a half &middot; Coffee after &middot; Children
welcome &middot; Dress as you like</strong></p>
<p class="note">Wording to confirm. Pattern borrowed from St Erkenwald's Barking,
the tournament runner-up.</p>""",
        None,
    ),
    "sunday": (
        "THIS SUNDAY CARD",
        """<h3>Sunday 14 December &middot; All Age Worship</h3>
<p>10.30am at St Thomas'. Children welcome for the whole service. Coffee and cake after.</p>
<p class="note">Fed by the single All Age rule agreed in the decisions log: fourth
Sunday of the month, 20 December in Advent.</p>""",
        None,
    ),
    "churches": (
        "OUR FAMILY OF CHURCHES",
        """<div class="cards three">
<div class="box"><h3>St Thomas'</h3><p>York Buildings. Sundays 10.30am.</p><a class="btn" href="{stthomas}">St Thomas'</a></div>
<div class="box"><h3>St John's, West Ashton</h3><p>Sunday services and weekday groups.</p><a class="btn" href="{stjohns}">St John's</a></div>
<div class="box"><h3>Holy Trinity</h3><p>Summer services. Parent and Toddlers every Monday.</p><a class="btn" href="{holytrinity}">Holy Trinity</a></div>
</div>""",
        None,
    ),
    "faces": (
        "FACES AND QUOTES",
        """<div class="cards three">
"""
        + "".join(
            f'<div class="box">{img("Consented photo", )}<h3>Name and role</h3>'
            f'<p>One sentence about them.</p></div>'
            for _ in range(3)
        )
        + """</div>
<p><a class="btn" href="{team}">Meet the team</a></p>""",
        "Photos only with consent. The audit found the current banners do not represent the church.",
    ),
    "regulars": (
        "FOR REGULARS",
        """<div class="cards two">
<div class="box"><h3>This week's news</h3><p>Readable on the page, not a PDF link.</p><a class="btn" href="{news}">Read the Weekly News</a></div>
<div class="box"><h3>Watch online</h3><p>Livestream and past sermons.</p><a class="btn" href="{watch}">Watch and listen</a></div>
</div>""",
        None,
    ),
    "vision": (
        "VISION LINE",
        """<p><strong>Christ Focussed, Community Facing, Church Family</strong></p>
<p class="note">Verse chosen by leadership, per Andrew Palmer's proposal. The
daily Bible message widget is removed: it currently shows "No Daily message
available".</p>""",
        None,
    ),
    "safeguarding": (
        "SAFEGUARDING LINE",
        """<p>Our Parish Safeguarding Officer is Martyn Whittock.
<a href="{safeguarding}">Read the policy and contacts</a>.</p>""",
        "One sentence and a link. Not a menu item: 74% of the measured market puts it there, and it is a compliance signal rather than a visitor one.",
    ),
    "findus": (
        "FIND US",
        """<div class="cards two">
<div class="box"><h3>St Thomas Church</h3><p>York Buildings, Trowbridge BA14 8PT</p>
<p>Office hours 9.30am to 1pm, Tuesday to Friday.<br>01225 777331</p></div>
<div class="box">{img("Map placeholder")}</div>
</div>""",
        None,
    ),
}


def home_body(tokens: dict, order: list[str]) -> str:
    """Render the homepage blocks in the given order."""
    out = []
    for key in order:
        label, template, note = HOME_COMMON_BLOCKS[key]
        html = template.format(**tokens)
        block = f'<div class="box"><span class="label">{label}</span>{html}</div>'
        if note:
            block += f'<p class="note">{note}</p>'
        out.append(block)
    return "\n".join(out)