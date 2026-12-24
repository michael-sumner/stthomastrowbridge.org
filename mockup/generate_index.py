#!/usr/bin/env python3
"""Write the single landing page for the board.

There is one Cloudflare Pages project serving all six trees, so there is one
index. It links the three navigation wireframes (homepage and menu) and the
three page-layout templates (what a page looks like), and explains the
difference.

Run after generate.py and generate_layouts.py.
"""

from __future__ import annotations

import os

from build import CSS

HERE = os.path.dirname(os.path.abspath(__file__))

INDEX = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>St Thomas' Trowbridge: website wireframes (low fidelity)</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
<h1>St Thomas' Trowbridge: website wireframes</h1>
<p>Low fidelity. Placement, components and site architecture only. Not visual
design, and not a usability finding.</p>

<h2>1. Navigation: what the homepage and the menu should be</h2>
<p>Three options. Pick the approach. Subpages in this set are placeholders.</p>

<div class="box">
<span class="label">OPTION A</span>
<h3><a href="/option-a/">Incremental: eight items</a></h3>
<p>The menu from <code>redesign/03</code>, with Families and Kids and Youth as
separate items. Plan Your Visit is a persistent header button. Service time and
address sit in the utility bar.</p>
<p><strong>Menu:</strong> Plan Your Visit, Families, Kids and Youth, What's On,
Our Churches, Groups and Care, Weddings Baptisms and Funerals, About Us.</p>
</div>

<div class="box">
<span class="label">OPTION B</span>
<h3><a href="/option-b/">Radical rethink: four questions</a></h3>
<p>The menu stops describing church structure and describes the four questions a
visitor arrives with. <em>I'm new here</em> replaces <em>Plan Your Visit</em>
because it names the visitor's state, not the church's content.</p>
<p><strong>Menu:</strong> I'm new here, Sunday, Family and under-18s, Already part
of us, Plan something.</p>
</div>

<div class="box">
<span class="label">OPTION C</span>
<h3><a href="/option-c/">Task-first: two doors</a></h3>
<p>The homepage asks one question: are you new here, or already part of the church? Tests
whether two destinations is workable when the market median is 13 menu items.</p>
<p><strong>Menu:</strong> Join us on a Sunday, With children, Life events, About the
parish.</p>
</div>

<h2>2. Layout: what a page looks like</h2>
<p>Three templates, one per tournament finalist. Each has a homepage, a section
page, a subpage, Contact and Safeguarding.</p>

<div class="box">
<span class="label">LAYOUT 1</span>
<h3><a href="/layout-1/">Christ Church Mayfair</a> (winner, 20 of 20)</h3>
<p>Six-item menu. Families and Students at the top level. People in the hero. Two
action-shaped calls to action.</p>
</div>

<div class="box">
<span class="label">LAYOUT 2</span>
<h3><a href="/layout-2/">St Erkenwald's Barking</a> (runner-up, 10 of 20)</h3>
<p>Persistent Plan your visit button. Service time and address on every page.
Reassurance line. Live event card.</p>
</div>

<div class="box">
<span class="label">LAYOUT 3</span>
<h3><a href="/layout-3/">Stanwix Parish</a> (third, 0 of 20)</h3>
<p>Eight-item menu with Children and Youth at the top level. Structurally sound,
less distinctive for a newcomer.</p>
</div>

<h2>3. Eleven positions: the decision set</h2>
<p>Each option resolves one design question the data leaves open, and states
the evidence behind it. Three tags are used: <strong>MEASURED</strong> means
read off 5,399 scored church websites (5,387 after excluding 12 non-church
sites), <strong>MIXED</strong> means some measured evidence plus judgement,
<strong>JUDGEMENT</strong> means my scoring with no data behind it.</p>

{TEN}

<h2>4. How to decide</h2>
<p>Eleven options are not a specification. The board decides five separate
questions, not eleven pictures:</p>
<ol>
<li>Where do service times go?</li>
<li>Who is the first call to action for?</li>
<li>Do children and families get a top-level menu slot?</li>
<li>How long is the menu?</li>
<li>Should photographs lead the homepage?</li>
</ol>
<p>Vote on the questions, record the counts, then check the vote against the
evidence and write down what was left undecided. Full method in
<code>redesign/07-boardroom-decision.md</code>.</p>
<p><strong>Cost is not in these wireframes.</strong> A ten-item menu with deep
dropdowns costs more content and more upkeep than a four-item one. That belongs
in the decision and is not modelled here.</p>

<h2>Why B and C exist</h2>
<p>Across 5,399 scored church websites the median menu is 13 top-level items,
only 33% surface family content, and only 40% carry any visit-related navigation.
A stays inside that norm with a better menu. B and C break it on purpose.</p>
<p>Sources: <code>research/church-websites/01-website-research.md</code>,
<code>02-inspirational-sites.md</code>, <code>03-tournament-winners.md</code>.</p>

<div class="note">Every page carries <code>noindex,nofollow</code> in its meta
tags. The newer Cloudflare Pages API does not apply a <code>_headers</code> file,
so the meta tags are what carry it.</div>
</div>
</body>
</html>
"""


TAG_LABEL = {
    "measured": "MEASURED",
    "mixed": "MIXED",
    "judgement": "JUDGEMENT",
}


def ten_html() -> str:
    """Build the ten-option cards from the generator's own data.

    Reading the list from generate_ten rather than retyping it means the index
    cannot drift from what is actually built.
    """
    from generate_ten import EVIDENCE, OPTIONS

    out = []
    for i, (slug, label, note, ev_key, nav, cta, _body, rationale) in enumerate(
        OPTIONS, 1
    ):
        menu = " · ".join(name for name, _ in nav)
        out.append(
            f'<div class="box">\n'
            f'<span class="label">OPTION {i}</span>\n'
            f'<h3><a href="/{slug}/">{label}</a></h3>\n'
            f'<p>{note}</p>\n'
            f'<p><strong>Menu:</strong> {menu}.</p>\n'
            f'<p><strong>Evidence:</strong> {EVIDENCE[ev_key]} {rationale}</p>\n'
            f'</div>'
        )
    return "\n\n".join(out)


def main() -> int:
    html = INDEX.replace("__CSS__", CSS).replace("{TEN}", ten_html())
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    print("index.html written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
