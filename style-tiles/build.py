#!/usr/bin/env python3
"""Build the St Thomas' style tiles into dist/.

Run:  python3 build.py            (deploy with ./deploy.sh)

A style tile shows type, colour and interface parts without a page layout. The
tiles share one set of components; only the variables in TILES differ, so
the compare page is a fair comparison. The build fails if any text pairing
misses WCAG 2.2 AA (4.5:1) or any control edge misses 3:1.
"""
import html
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "dist")
e = html.escape

TILES = [
    {
        "slug": "church-family", "name": "Church Family", "group": "new",
        "line": "The church on your leaflets, made easier to read.",
        "adjectives": ["Familiar", "Warm", "Clear", "Rooted"],
        "why": "People who know the leaflets will recognise it, and people who struggle with small or fancy type can still read it. It takes one part from each of the first four tiles, chosen on our judgement, not on user testing.",
        "cost": "Two font families to look after instead of one. Headings are heavier than the Garet Bold on your slide, because the free website files only include Book and Heavy.",
        "scales": [3, 3, 4, 3],
        "fonts": ("Garet Heavy", "Atkinson Hyperlegible"),
        "pattern": "family", "pattern_names": ["Circles and arches", "Church drawing", "Sky"],
        "photo": "Faces first, with the building behind. One clear subject, no text laid over it.",
        "v": dict(bg="#FFFBF6", surface="#FFFFFF", ink="#0B1220", muted="#3D4759", head="#012A63",
                  btn="#012A63", btnfg="#FFFFFF", hover="#013B85", accent="#B94E10", link="#012A63",
                  line="#D9C9B8", field="#4A5A78", focus="#B94E10", note="#012A63", noteink="#FFFFFF", noteic="#FF9A4D"),
        "palette": [("Navy", "#012A63", "Headings, buttons, notices", "brand"), ("Brand orange", "#F37C22", "Give button, highlights, shapes", "brand"),
                    ("Dark orange", "#B94E10", "Taglines, icons, focus", "dark"), ("Sky", "#CFE3F5", "Quiet panels", "new"), ("Warm white", "#FFFBF6", "Page", "new")],
        "css": "--hf:'Garet';--bf:'Atkinson';--hw:700;--r:12px;--br:8px;--bw:2px;--fs:20px;--lh:1.6;--h1:38px;--ls:0",
        "changes": ("What it takes from each source", ("Taken from", "What", "Why"), [
            ("Your leaflets", "Garet headings, navy, orange, circles and arches", "The website and the print should look like one church."),
            ("Plain and Clear", "Atkinson Hyperlegible for reading text, at 20px", "Capital I, small l and 1 have clearly different shapes. In Garet they are nearly the same."),
            ("Open Door", "Warm page, sky panels, rounded corners", "Friendly, with less glare than pure white."),
            ("Quiet Stone", "The church building, using your own drawing", "Regulars and wedding couples know that building."),
            ("Bright Sunday", "Solid navy with white text, for notices only", "Strong impact without making whole pages dark."),
        ]),
    },
    {
        "slug": "clear-and-kind", "name": "Clear and Kind", "group": "new",
        "line": "Plain and Clear, warmed up with the colours of Open Door.",
        "adjectives": ["Clear", "Kind", "Practical", "Warm"],
        "why": "Keeps the largest, plainest type for older readers and swaps the cool blue for something friendlier.",
        "cost": "It does not use Garet, so it will not match the leaflets. Orange as the main button is less solemn on funeral pages.",
        "scales": [3, 3, 4, 2],
        "fonts": ("Atkinson Hyperlegible", "Atkinson Hyperlegible"),
        "pattern": "kind", "pattern_names": ["Solid blocks", "Confetti dots", "Plain sky"],
        "photo": "Faces first, one clear subject, always captioned.",
        "v": dict(bg="#FFF6EE", surface="#FFFFFF", ink="#0B1220", muted="#3D4759", head="#012A63",
                  btn="#F37C22", btnfg="#012A63", hover="#FF9A4D", accent="#B94E10", link="#A8450C",
                  line="#012A63", field="#012A63", focus="#012A63", note="#CFE3F5"),
        "palette": [("Brand orange", "#F37C22", "Buttons, with navy text", "brand"), ("Navy", "#012A63", "Headings, borders", "brand"),
                    ("Dark orange", "#B94E10", "Small accents", "dark"), ("Sky", "#CFE3F5", "Quiet panels", "new"), ("Peach", "#FFF6EE", "Page", "new")],
        "css": "--hf:'Atkinson';--bf:'Atkinson';--hw:700;--r:4px;--br:4px;--bw:2px;--fs:20px;--lh:1.6;--h1:42px;--ls:0",
        "changes": ("What it takes from each tile", ("Taken from", "What", "Why"), [
            ("Plain and Clear", "Font, 20px text, bold outlines, square shapes", "Designed for readers with low vision, and the largest text of the first four."),
            ("Open Door", "Orange buttons, peach page, sky panels", "Warmer than the white and pale blue of Plain and Clear."),
        ]),
    },
    {
        "slug": "familiar-flame", "name": "Familiar Flame", "group": "new",
        "line": "The welcome slide and the leaflets, carried over to the website.",
        "adjectives": ["Familiar", "Confident", "Warm", "Rounded"],
        "why": "The closest match to what people already hold in their hands: Garet throughout, navy, orange, circles and arches.",
        "cost": "Garet is a wide font, so less fits on a phone screen, and its capital I and small l look almost the same. Headings are heavier than the Garet Bold on your slide, because the free website files only include Book and Heavy.",
        "scales": [4, 4, 3, 4],
        "fonts": ("Garet Heavy", "Garet Book"),
        "pattern": "flame", "pattern_names": ["Circles and rings", "Arch panel", "Church drawing"],
        "photo": "Cropped into circles and arches, as on the leaflet.",
        "v": dict(bg="#FFFFFF", surface="#F1F4F9", ink="#14213A", muted="#4A5568", head="#012A63",
                  btn="#012A63", btnfg="#FFFFFF", hover="#013B85", accent="#B94E10", link="#012A63",
                  line="#C4CBD5", field="#6B7686", focus="#B94E10", note="#F37C22", noteink="#012A63", noteic="#012A63"),
        "palette": [("Navy", "#012A63", "Headings, buttons, text on orange", "brand"), ("Brand orange", "#F37C22", "Panels, with navy text", "brand"),
                    ("Deep orange", "#DC661F", "Shapes only, no text", "brand"), ("Dark orange", "#B94E10", "Taglines and icons", "dark"), ("White", "#FFFFFF", "Page", "brand")],
        "css": "--hf:'Garet';--bf:'Garet';--hw:700;--r:24px;--br:999px;--bw:2px;--fs:18px;--lh:1.65;--h1:38px;--ls:0",
        "changes": ("What changes from your leaflets", ("In print now", "On this tile", "Why"), [
            ("Orange tagline on white, contrast 2.7:1", "Dark orange, 5.0:1", "Text needs 4.5:1. The brand orange is hard to read for older eyes."),
            ("White text on orange, 2.7:1 to 3.5:1", "Navy text on brand orange, 5.1:1", "Same reason, and it still looks like you."),
            ("Small text with lines 1.3 to 1.4 apart", "18px text with lines 1.65 apart", "Garet is wide and round, so it needs room."),
            ("Some paragraphs stretched to both edges", "Lined up on the left", "Stretching leaves uneven gaps that are harder for people with dyslexia."),
            ("Headings in capitals, and three fonts", "Normal capitals, one font", "GOV.UK advises against capitals for readers with dyslexia. Garet was already on both pieces."),
        ]),
    },
    {
        "slug": "quiet-stone", "name": "Quiet Stone",
        "line": "A parish church that has been here a long time and will be here next Sunday.",
        "adjectives": ["Rooted", "Calm", "Reverent", "Dependable"],
        "why": "Speaks to long-standing members, and to families arranging a wedding, baptism or funeral.",
        "cost": "Serif headings are the weakest match for the parish's request for dyslexia-friendly fonts. It could also feel formal to a parent who has never been.",
        "scales": [1, 1, 2, 3],
        "fonts": ("Source Serif 4", "Source Sans 3"),
        "pattern": "lancet", "pattern_names": ["Lancet windows", "Fine rule", "Plain limestone"],
        "photo": "Natural light, building and people together, square corners.",
        "v": dict(bg="#FFFFFF", surface="#EEF0F2", ink="#1B2433", muted="#4A5568", head="#012A63",
                  btn="#012A63", btnfg="#FFFFFF", hover="#013B85", accent="#B94E10", link="#012A63",
                  line="#C4CBD5", field="#6B7686", focus="#B94E10"),
        "palette": [("Navy", "#012A63", "Headings, buttons, links", "brand"), ("Dark orange", "#B94E10", "Small accents, focus", "dark"),
                    ("Limestone", "#EEF0F2", "Panels", "new"), ("Slate", "#4A5568", "Secondary text", "new"), ("White", "#FFFFFF", "Page", "new")],
        "css": "--hf:'Source Serif';--bf:'Source Sans';--hw:600;--r:0px;--br:0px;--bw:1px;--fs:18px;--h1:44px;--ls:-.01em",
    },
    {
        "slug": "open-door", "name": "Open Door",
        "line": "The kind faces and hot drinks that greet a new parent on a Monday morning.",
        "adjectives": ["Friendly", "Kind", "Homely", "Cheerful"],
        "why": "Speaks to young families, about 15% of the congregation by the church's own estimate.",
        "cost": "The softest of the four. It needs care on funeral and safeguarding pages, where rounded and cheerful can feel wrong.",
        "scales": [4, 3, 5, 4],
        "fonts": ("Nunito", "Nunito"),
        "pattern": "bunting", "pattern_names": ["Bunting", "Confetti dots", "Plain sky"],
        "photo": "Faces first, close up, rounded frame. Consent needed for every person.",
        "v": dict(bg="#FFF6EE", surface="#FFFFFF", ink="#1F2A3D", muted="#54586A", head="#012A63",
                  btn="#F37C22", btnfg="#012A63", hover="#FF9A4D", accent="#B94E10", link="#A8450C",
                  line="#F0CDB0", field="#8A6A52", focus="#012A63"),
        "palette": [("Brand orange", "#F37C22", "Buttons, with navy text", "brand"), ("Navy", "#012A63", "Headings", "brand"),
                    ("Dark orange", "#B94E10", "Small accents", "dark"), ("Sky", "#CFE3F5", "Quiet panels", "new"), ("Peach", "#FFF6EE", "Page", "new")],
        "css": "--hf:'Nunito';--bf:'Nunito';--hw:800;--r:16px;--br:999px;--bw:2px;--fs:18px;--h1:42px;--ls:-.015em",
    },
    {
        "slug": "plain-and-clear", "name": "Plain and Clear",
        "line": "The time, the place and the phone number, readable without your glasses.",
        "adjectives": ["Clear", "Practical", "Honest", "Accessible"],
        "why": "Speaks to people aged 65 or over, about 65% of the congregation by the church's own estimate, and to anyone in a hurry. Atkinson Hyperlegible was drawn for readers with low vision.",
        "cost": "The least decorative. Without good photographs it could look like an official form.",
        "scales": [3, 2, 3, 1],
        "fonts": ("Atkinson Hyperlegible", "Atkinson Hyperlegible"),
        "pattern": "blocks", "pattern_names": ["Solid blocks", "Bold rule", "Pale blue"],
        "photo": "One clear subject, no text laid over it, always captioned.",
        "v": dict(bg="#FFFFFF", surface="#E6EDF7", ink="#0B1220", muted="#333F52", head="#012A63",
                  btn="#012A63", btnfg="#FFFFFF", hover="#013B85", accent="#B94E10", link="#012A63",
                  line="#012A63", field="#012A63", focus="#B94E10"),
        "palette": [("Navy", "#012A63", "Headings, buttons, borders", "brand"), ("Brand orange", "#F37C22", "Highlights, with navy text", "brand"),
                    ("Dark orange", "#B94E10", "Focus, small accents", "dark"), ("Pale blue", "#E6EDF7", "Panels", "new"), ("Ink", "#0B1220", "Body text", "new")],
        "css": "--hf:'Atkinson';--bf:'Atkinson';--hw:700;--r:4px;--br:4px;--bw:2px;--fs:20px;--h1:42px;--ls:0",
    },
    {
        "slug": "bright-sunday", "name": "Bright Sunday",
        "line": "Something is happening here this week, and there is room for you.",
        "adjectives": ["Lively", "Confident", "Current", "Outward-looking"],
        "why": "Speaks to newcomers, teenagers and younger adults who expect a site to feel up to date. Lexend was designed to make reading easier.",
        "cost": "A dark page is a big change for regulars. Long articles and printed pages would need a light version.",
        "scales": [5, 5, 4, 3],
        "fonts": ("Lexend", "Lexend"),
        "pattern": "rays", "pattern_names": ["Sun rays", "Diagonal", "Deep blue"],
        "photo": "Movement, music and groups, strong crops, edge to edge.",
        "v": dict(bg="#012A63", surface="#0A3C80", ink="#FFFFFF", muted="#C9D8EE", head="#FFFFFF",
                  btn="#F37C22", btnfg="#012A63", hover="#FF9A4D", accent="#FF9A4D", link="#FFB98A",
                  line="#3F6AA6", field="#8FB0DA", focus="#FFFFFF"),
        "palette": [("Navy", "#012A63", "Page", "brand"), ("Brand orange", "#F37C22", "Buttons, with navy text", "brand"),
                    ("Deep blue", "#0A3C80", "Panels", "new"), ("Light orange", "#FFB98A", "Links", "new"), ("White", "#FFFFFF", "Text", "new")],
        "css": "--hf:'Lexend';--bf:'Lexend';--hw:700;--r:8px;--br:8px;--bw:2px;--fs:17px;--h1:42px;--ls:-.025em",
    },
]
for _t in TILES:
    _v = _t["v"]
    _v.setdefault("note", "#CFE3F5" if _t["slug"] == "open-door" else _v["surface"])
    _v.setdefault("noteink", _v["ink"])
    _v.setdefault("noteic", _v["accent"])
    _v["press"] = "#EC7319" if _v["btn"] == "#F37C22" else "#001A40"
# Garet Bold and Regular need a paid web licence. When the licensed files are in
# fonts/, use them in place of the free Heavy and Book, and update the wording.
HEAVY_NOTE = " Headings are heavier than the Garet Bold on your slide, because the free website files only include Book and Heavy."
GARET = {"heavy": "bold", "book": "regular"}
LICENSED = {free: paid for free, paid in GARET.items() if os.path.exists(os.path.join(HERE, "fonts", f"garet-{paid}.woff2"))}
for _t in TILES:
    for _free, _paid in LICENSED.items():
        _t["fonts"] = tuple(f.replace(f"Garet {_free.title()}", f"Garet {_paid.title()}") for f in _t["fonts"])
    if "heavy" in LICENSED:
        _t["cost"] = _t["cost"].replace(HEAVY_NOTE, "")
SRC = {"brand": "Parish palette", "dark": "Parish orange, darkened to be readable", "new": "Added for this tile"}
PARTS = ["Type", "Colours", "Buttons", "Patterns"]
SCALES = [("Traditional", "Modern"), ("Quiet", "Lively"), ("Formal", "Informal"), ("Plain", "Decorative")]


# ---------------------------------------------------------------- contrast
def lum(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)


PAIRS = [("Body text", "ink", "bg", 4.5), ("Body text on panels", "ink", "surface", 4.5), ("Secondary text", "muted", "bg", 4.5),
         ("Secondary text on panels", "muted", "surface", 4.5), ("Headings", "head", "bg", 4.5), ("Links", "link", "bg", 4.5),
         ("Links on panels", "link", "surface", 4.5), ("Button text", "btnfg", "btn", 4.5), ("Button text, pointer over", "btnfg", "hover", 4.5), ("Button text, pressed", "btnfg", "press", 4.5),
         ("Tagline", "accent", "bg", 4.5),
         ("Notice text", "noteink", "note", 4.5), ("Notice icon", "noteic", "note", 3), ("Form field edge", "field", "bg", 3), ("Focus ring", "focus", "bg", 3), ("Focus ring on panels", "focus", "surface", 3)]


def check():
    bad = [(t["name"], n, round(ratio(t["v"][a], t["v"][b]), 2)) for t in TILES for n, a, b, need in PAIRS
           if ratio(t["v"][a], t["v"][b]) < need]
    if bad:
        sys.exit(f"contrast failures: {bad}")


# -------------------------------------------------------------- components
ICON = {
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21c4-5 7-8 7-11a7 7 0 0 0-14 0c0 3 3 6 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-4 2.5-6 6-6s6 2 6 6"/><path d="M16 5.5a3 3 0 0 1 0 5M17.5 14.5c2.300.7 3.5 2.600 3.5 5.5"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1.5 1.5 0 0 1-1.5 1.5C10.5 20 4 13.5 3.5 5.5A1.5 1.5 0 0 1 5 4z"/>',
}


def icon(k):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def wrap(t, inner, cls=""):
    return f'<div class="tile t-{t["slug"]} {cls}">{inner}</div>'


def palette(t):
    return '<ul class="pal">' + "".join(
        f'<li><span class="chip" style="background:{h}"></span><strong>{n}</strong><code>{h}</code><span>{u}</span>'
        f'<span class="src">{SRC[s]}</span></li>' for n, h, u, s in t["palette"]) + "</ul>"


def kind(t):
    hf, bf = t["fonts"]
    v = t["v"]
    return f"""<p class="s-h1">Welcome to St Thomas'</p><p class="spec">Main heading: {hf}, {v['head']}</p>
<p class="s-tag">Christ Focussed, Community Facing, Church Family</p><p class="spec">Tagline: {bf}, {v['accent']}</p>
<p class="s-h2">Sundays at 10.30am</p><p class="spec">Subheading: {hf}, {v['head']}</p>
<p class="s-body">The service lasts about an hour and a half, with refreshments afterwards. Children are welcome at every service, and there is no dress code.</p>
<p class="spec">Body text: {bf}, {v['ink']}</p>
<p class="s-body"><a class="demo">What to expect on a Sunday</a></p><p class="spec">Text link: {bf}, {v['link']}</p>
<p class="alike"><span>I l 1</span> <span>O 0</span> <span>b d</span> <span>p q</span> <span>rn m</span></p><p class="spec">Look-alike letters. Can you tell each group apart?</p>"""


def buttons(t):
    return """<div class="btns"><button type="button" class="b b1">Plan your visit</button>
<button type="button" class="b b2">See what's on</button><button type="button" class="b b3">Give</button></div>"""


def states(t):
    return """<div class="states"><span><button type="button" class="b b1">Plan your visit</button><small>Normal</small></span>
<span><button type="button" class="b b1 is-hover">Plan your visit</button><small>Pointer over</small></span>
<span><button type="button" class="b b1 is-press">Plan your visit</button><small>Pressed</small></span>
<span><button type="button" class="b b1 is-focus">Plan your visit</button><small>Keyboard focus</small></span>
<span><button type="button" class="b b1" disabled>Plan your visit</button><small>Unavailable</small></span></div>"""


def card(t):
    return f"""<div class="s-card"><p class="s-h3">Parent and Toddlers</p>
<ul class="facts"><li>{icon('clock')}Mondays in term time, 10am to 11.45am</li><li>{icon('pin')}Holy Trinity Church</li><li>{icon('people')}Birth to school age</li></ul>
<a class="demo">About the group</a></div>"""


def form(t, uid):
    return f"""<div class="s-form"><label for="n-{uid}">Your name</label><input id="n-{uid}" type="text" autocomplete="off">
<label class="ck"><input type="checkbox" checked> Send me the Weekly News</label></div>"""


def navs(t):
    return """<div class="s-nav"><span class="on">What's On</span><span>Families</span><span>About Us</span></div>"""


def textures(t):
    p = t["pattern"]
    return '<div class="tex">' + "".join(
        f'<figure><div class="px {p}-{i}"></div><figcaption>{n}</figcaption></figure>' for i, n in enumerate(t["pattern_names"], 1)) + "</div>"


def scales(t):
    rows = ""
    for (a, b), n in zip(SCALES, t["scales"]):
        dots = "".join(f'<i class="{"at" if i == n else ""}"></i>' for i in range(1, 6))
        rows += f'<li><span>{a}</span><span class="dots" role="img" aria-label="{n} of 5 from {a} to {b}">{dots}</span><span>{b}</span></li>'
    return f'<ul class="scales">{rows}</ul>'


# ------------------------------------------------------------------- shell
NAV = [("All tiles", "/"), ("Compare", "/compare/"), ("Record your choice", "/choose/"), ("Sources", "/sources/")]


def curl(doc):
    """Turn straight apostrophes in visible text into the curved ones used in the parish's print."""
    parts = re.split(r"(<script.*?</script>|<[^>]+>)", doc, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(r"(?<=\w)'", "\u2019", p) for p in parts)


def page(path, title, body, desc):
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{n}</a></li>' for n, h in NAV)
    doc = f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet"><meta name="googlebot" content="noindex, nofollow">
<link rel="icon" href="data:,"><link rel="stylesheet" href="/style.css"></head><body ontouchstart="">
<a class="skip" href="#main">Skip to main content</a>
<header class="top"><a class="brand" href="/">St Thomas' style tiles</a><nav aria-label="Main"><ul>{nav}</ul></nav></header>
<main id="main" tabindex="-1">{body}</main>
<footer><p>For PCC review. Style only: page layouts are in the <a href="https://stthomastrowbridge-wireframes.michael-42d.workers.dev/">wireframes</a>, and agreed rules go in the <a href="https://stthomastrowbridge-styleguide.michael-42d.workers.dev/">styleguide</a>.</p></footer>
</body></html>"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(curl(doc))


def index():
    def cards(group):
        return "".join(f"""<li>{wrap(t, f'''<p class="s-h2">{t["name"]}</p><p class="s-body">{t["line"]}</p>
<div class="strip" aria-hidden="true">{"".join(f'<span style="background:{h}"></span>' for _, h, _, _ in t["palette"])}</div>
<p class="adj">{", ".join(t["adjectives"])}</p>
<a class="b b1" href="/{t["slug"]}/">See this tile<span class="vh">: {t["name"]}</span></a>''')}</li>""" for t in TILES if t.get("group", "first") == group)
    page("/", "St Thomas' Trowbridge style tiles", f"""<div class="intro"><h1>How St Thomas' could look</h1>
<p>Each tile uses the parish navy and orange with a different personality. Pick the one that feels most like the church you know, then tell us why.</p></div>
<h2 class="sec">Start with these three</h2><p class="secp">They build on your leaflets and on the first round of ideas. Church Family is the one we recommend.</p>
<ul class="grid4">{cards("new")}</ul>
<h2 class="sec">The first four ideas</h2><p class="secp">Kept so you can see where the new ones started.</p>
<ul class="grid4">{cards("first")}</ul>
<section class="text"><h2>How to choose</h2><ol>
<li><strong>Judge the style, not the layout.</strong> Nothing here shows where things go on a page.</li>
<li><strong>Think of one person first.</strong> A parent who has never been, or a member of 40 years. Which tile would they trust?</li>
<li><strong>Choose one tile as the base.</strong> You can borrow one part from another. More than that and the result stops looking like one church.</li></ol>
<p><a class="cta" href="/compare/">Compare them side by side</a></p></section>""",
         "Visual directions for the St Thomas' Trowbridge website, for PCC review.")


def tile_page(i, t):
    nxt = TILES[(i + 1) % len(TILES)]
    rows = "".join(f'<tr><td>{n}</td><td>{ratio(t["v"][a], t["v"][b]):.1f}:1</td><td>{need}:1</td></tr>' for n, a, b, need in PAIRS)
    ch = ""
    if "changes" in t:
        title, heads, items = t["changes"]
        ch = (f'<section class="text wide"><h2>{title}</h2><div class="tw"><table class="chg"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
              + "".join(f"<tr><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for x, y, z in items) + "</tbody></table></div></section>")
    sheet = wrap(t, f"""<div class="head"><div class="logo"><img src="/img/logo.png" width="342" height="227" alt="St Thomas' Church Trowbridge logo"></div>
<div><h1 class="s-h1">{t['name']}</h1><p class="spec">St Thomas' Trowbridge, style tile, version 1. Samples only: the links and buttons do nothing.</p></div></div>
<div class="cols"><div>
<h2 class="lab">Colours</h2>{palette(t)}
<h2 class="lab">Patterns</h2>{textures(t)}
<h2 class="lab">Buttons</h2>{buttons(t)}{states(t)}
<h2 class="lab">Menu</h2>{navs(t)}
<h2 class="lab">Notice</h2><p class="s-note">{icon('phone')}<span>The church office is open 9.30am to 1pm, Tuesday to Friday. Call 01225 777331.</span></p>
</div><div>
<h2 class="lab">Type</h2>{kind(t)}
<h2 class="lab">In words</h2><p class="words">{"".join(f"<span>{a}</span>" for a in t['adjectives'])}</p>
<h2 class="lab">Event card</h2>{card(t)}
<h2 class="lab">Form</h2>{form(t, t['slug'])}
<h2 class="lab">Photographs</h2><p class="s-body">{t['photo']}</p>
</div></div>""", "sheet")
    page(f"/{t['slug']}/", f"{t['name']}: St Thomas' style tiles", f"""{sheet}
<section class="text two"><div><h2>What it does well</h2><p>{t['why']}</p></div><div><h2>What it costs</h2><p>{t['cost']}</p></div></section>
{ch}
<section class="text two"><div><h2>Where it sits</h2>{scales(t)}<p class="fine">These positions, and the words on the tile, are the designer's judgement. The parish has not been surveyed on style.</p></div>
<div><h2>Contrast</h2><table><thead><tr><th>Pairing</th><th>Measured</th><th>Needs</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<p class="text next"><a class="cta" href="/choose/?tile={t['slug']}">Choose {t['name']}</a> <a href="/{nxt['slug']}/">Next tile: {nxt['name']}</a></p>""", t["line"])


def compare():
    def row(title, note, fn):
        cells = "".join(f'<li data-t="{t["slug"]}">{wrap(t, f"<p class=who>{t["name"]}</p>" + fn(t))}</li>' for t in TILES)
        return f'<section class="row"><h2>{title}</h2><p>{note}</p><ul class="grid4">{cells}</ul></section>'
    body = """<div class="intro"><h1>Compare the tiles</h1><p>The same words and the same parts in every column. Only the style changes.</p></div>
<fieldset id="show" hidden><legend>Show these tiles (three or four at a time is easiest)</legend>""" + "".join(
        f'<label><input type="checkbox" value="{t["slug"]}"{" checked" if t.get("group") == "new" else ""}> {t["name"]}</label>' for t in TILES) + "</fieldset>"
    body += row("Type", "Read the paragraph at arm's length. Which is easiest?", kind)
    body += row("Colours", "Each swatch says whether it is a parish colour or an addition the PCC would be agreeing to.", palette)
    body += row("Buttons and menu", "Which would you be happiest to press?", lambda t: buttons(t) + navs(t))
    body += row("Event card", "Imagine this for a toddler group, then for a memorial service.", card)
    body += row("Form", "Used for contacting the office and booking a room.", lambda t: form(t, "c-" + t["slug"]))
    body += row("Patterns", "For backgrounds, posters and social posts.", textures)
    body += row("Personality", "The designer's view of where each tile sits.", scales)
    body += '<p class="text next"><a class="cta" href="/choose/">Record your choice</a></p>'
    body += """<script>const s=document.getElementById('show');s.hidden=false;
const u=()=>{for(const c of s.querySelectorAll('input'))for(const l of document.querySelectorAll('[data-t="'+c.value+'"]'))l.hidden=!c.checked};
s.addEventListener('change',u);u();</script>"""
    page("/compare/", "Compare: St Thomas' style tiles", body, "The style tiles side by side.")


def choose():
    base = "".join(f'<label class="opt"><input type="radio" name="base" value="{t["name"]}" data-slug="{t["slug"]}" required> <span><strong>{t["name"]}</strong> {", ".join(t["adjectives"])}</span></label>' for t in TILES)
    parts = "".join(f'<optgroup label="{t["name"]}">' + "".join(f"<option>{p}, from {t['name']}</option>" for p in PARTS) + "</optgroup>" for t in TILES)
    sc = ""
    for i, (a, b) in enumerate(SCALES):
        r = "".join(f'<label><input type="radio" name="s{i}" value="{n}"><span class="vh">{n} of 5, {a} to {b}</span></label>' for n in range(1, 6))
        sc += f'<fieldset class="sc"><legend class="vh">{a} or {b}</legend><span>{a}</span>{r}<span>{b}</span></fieldset>'
    page("/choose/", "Record your choice: St Thomas' style tiles", f"""<div class="intro"><h1>Record your choice</h1>
<p>Fill this in on your own before the meeting, so every voice is heard. It takes about 3 minutes.</p></div>
<form id="f" class="text" method="post" action="/api/choice"><label for="who">Your name (optional)</label><input id="who" name="name" type="text" autocomplete="name" maxlength="100">
<div class="trap" aria-hidden="true"><label for="lb">Leave this blank</label><input id="lb" name="leave_blank" tabindex="-1" autocomplete="off"></div>
<fieldset><legend>Which tile should be the base?</legend>{base}</fieldset>
<label for="borrow">One part to borrow from another tile (optional)</label><select id="borrow" name="borrow"><option value="">Nothing, keep it whole</option>{parts}</select>
<fieldset><legend>How should the website feel?</legend>{sc}</fieldset>
<label for="works">It works because</label><textarea id="works" name="works" rows="3" maxlength="2000"></textarea>
<label for="avoid">We should avoid</label><textarea id="avoid" name="avoid" rows="3" maxlength="2000"></textarea>
<p class="priv"><strong>Private.</strong> Your answer is encrypted on its way to us and in storage. Only Michael Sumner and the website team can read it, and we use it only to choose the website style.</p>
<div class="act"><button class="cta" id="send" type="submit">Send my choice</button></div>
<p id="msg" role="status"></p></form>
<script>const f=document.getElementById('f'),g=i=>document.getElementById(i);
const q=new URLSearchParams(location.search).get('tile');
for(const r of f.elements.base)if(r.dataset.slug===q)r.checked=true;
const own=()=>{{for(const o of g('borrow').options)o.disabled=!!f.elements.base.value&&o.text.endsWith('from '+f.elements.base.value);if(g('borrow').selectedOptions[0].disabled)g('borrow').value=''}};
f.addEventListener('change',own);own();
const id=crypto.randomUUID(),send=g('send'),msg=g('msg');let sent=false;
const say=(t,bad)=>{{msg.textContent=t;msg.className=bad?'bad':''}};
f.addEventListener('input',()=>{{if(sent){{sent=false;say('You changed your answer. Send it again to replace the first one.')}}}});
f.onsubmit=async ev=>{{ev.preventDefault();if(send.getAttribute('aria-disabled')==='true')return;
send.setAttribute('aria-disabled','true');send.textContent='Sending';say('');
const d=new FormData(f);d.set('id',id);
try{{const r=await fetch(f.action,{{method:'POST',body:d,signal:AbortSignal.timeout(15000)}}),t=await r.text();
if(r.ok){{sent=true;say(t)}}else say(t+' Your answers are still on this page.',true)}}
catch{{say('Your choice was not sent. Check your internet connection and try again. Your answers are still on this page.',true)}}
send.removeAttribute('aria-disabled');send.textContent='Send my choice'}};</script>""",
         "Record which style tile you prefer and why.")


def sources():
    with open(os.path.join(HERE, "sources.json"), encoding="utf-8") as fh:
        src = json.load(fh)
    li = "".join(f'<li><a href="{e(s["url"])}">{e(s["title"])}</a>{" (preview only, the rest is for members)" if s.get("partial") else ""}</li>' for s in src)
    page("/sources/", "Sources: St Thomas' style tiles", f"""<div class="intro"><h1>Where the method is from</h1>
<p>Samantha Warren created style tiles. We read her site, her article, her Photoshop template and {len(src)} more pages on the subject.</p></div>
<section class="text"><h2>What we took from them</h2><ul>
<li><strong>Two to four directions.</strong> CareerFoundry says two or three is often enough. Monkey Vision says two to four. One tile only gets polite agreement. There are now seven here, so the comparison opens with just three.</li>
<li><strong>Start from words, then style.</strong> Warren asks clients for adjectives first. The parish has not done that yet, so the words here are proposals. The scales on the choice page collect the real ones.</li>
<li><strong>No layouts.</strong> It keeps the discussion on style. The wireframes handle layout.</li>
<li><strong>Show buttons in every state, and check contrast early.</strong> Each tile lists its measured ratios.</li>
<li><strong>Do not ask for open feedback by email.</strong> Atomic Object found non-designers struggle with that, so the choice page asks specific questions, and the answers should be discussed in person.</li>
<li><strong>Beware mixing.</strong> Warren warns about a "Frankencomp", a patchwork of favourite bits. That is why you can borrow only one part.</li></ul>
<h2>What we could not include</h2><ul><li>A large logo file. The one here is the St Thomas' logo from the welcome slide, which is small. The combined benefice logo is still needed too.</li><li>Real photographs. None have been cleared with the people in them.</li></ul>
<h2>What we took from your printed material</h2><p>We measured the welcome slide and the "How to start with the Bible" leaflet: fonts, sizes, spacing and colours. The changes are listed on the <a href="/familiar-flame/">Familiar Flame</a> tile, and could be used in the next print run too.</p>
<ul><li><a href="https://accessibility.blog.gov.uk/2016/09/02/dos-and-donts-on-designing-for-accessibility/">Dos and don'ts on designing for accessibility, GOV.UK</a>: line text up on the left, and avoid italics and capitals for readers with dyslexia.</li>
<li><a href="https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html">Visual presentation, W3C</a>: lines at least 1.5 apart, and no text stretched to both edges.</li></ul>
<h2>Primary sources</h2><ul><li><a href="https://styletil.es/">Style Tiles, Samantha Warren</a></li><li><a href="https://alistapart.com/article/style-tiles-and-how-they-work/">Style Tiles and How They Work, A List Apart, 2012</a></li><li>Style_Tile_Template.psd, the template from styletil.es</li></ul>
<h2>Further reading</h2><ol>{li}</ol>
<h2>Fonts</h2><p>Source Serif 4, Source Sans 3, Nunito, Atkinson Hyperlegible and Lexend are free under the SIL Open Font License. Garet is by Spacetype, whose free licence allows use on websites. All are served from this site.</p></section>""",
         "The research behind the style tiles.")


def css():
    with open(os.path.join(HERE, "style.css"), encoding="utf-8") as fh:
        s = fh.read()
    for free, paid in LICENSED.items():
        s = s.replace(f"garet-{free}.woff2", f"garet-{paid}.woff2")
    for t in TILES:
        s += f"\n.t-{t['slug']}{{" + "".join(f"--{k}:{v};" for k, v in t["v"].items()) + t["css"] + "}"
    return s


def main():
    check()
    missing = [f for f in (f"garet-{LICENSED.get(k, k)}.woff2" for k in GARET) if not os.path.exists(os.path.join(HERE, "fonts", f))]
    if missing:
        sys.exit(f"missing fonts/{missing}: see README.md, Garet is not in the repo for licence reasons")
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(HERE, "fonts"), os.path.join(OUT, "fonts"))
    shutil.copytree(os.path.join(HERE, "img"), os.path.join(OUT, "img"))
    with open(os.path.join(OUT, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(css())
    with open(os.path.join(OUT, "_headers"), "w", encoding="utf-8") as fh:
        fh.write("/*\n  X-Robots-Tag: noindex, nofollow, noarchive, nosnippet\n")
    index()
    for i, t in enumerate(TILES):
        tile_page(i, t)
    compare()
    choose()
    sources()
    with open(os.path.join(HERE, "src", "options.js"), "w", encoding="utf-8") as fh:
        fh.write("// Written by build.py, so the Worker accepts exactly what the form offers.\n"
                 f"export const TILES = {json.dumps([t['name'] for t in TILES])}\nexport const PARTS = {json.dumps(PARTS)}\n")
    print(f"built {4 + len(TILES)} pages, {len(TILES) * len(PAIRS)} contrast checks passed")


if __name__ == "__main__":
    main()
