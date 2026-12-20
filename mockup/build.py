#!/usr/bin/env python3
"""Generate the three low-fidelity wireframe options for the St Thomas' site.

Each option is a separate static site under mockup/option-a/, option-b/,
option-c/, ready to deploy as its own Cloudflare Pages project. The point is
placement and structure, not visual design: boxes, labels, and working
navigation between pages.

Every page carries noindex,nofollow so the mockups never enter a search index.
"""

from __future__ import annotations

import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# One shared stylesheet: Balsamiq Sans, grey boxes, dashed borders, no colour.
CSS = """
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Regular.ttf") format("truetype");
  font-weight: 400;
  font-display: swap;
}
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Bold.ttf") format("truetype");
  font-weight: 700;
  font-display: swap;
}
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Italic.ttf") format("truetype");
  font-style: italic;
  font-display: swap;
}

* { box-sizing: border-box; }

body {
  font-family: "Balsamiq Sans", "Comic Sans MS", cursive, sans-serif;
  margin: 0;
  background: #f4f4f2;
  color: #222;
  line-height: 1.5;
}

.wrap { max-width: 1080px; margin: 0 auto; padding: 0 16px 64px; }

/* Every block is a wireframe box: dashed border, light fill. */
.box {
  border: 2px dashed #9a9a9a;
  background: #fff;
  padding: 16px;
  margin: 16px 0;
}
.box.solid { border-style: solid; }
.box h2, .box h3 { margin-top: 0; }

.label {
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #595959;
  display: block;
  margin-bottom: 6px;
}

/* Placeholder image: crossed box, the wireframe convention. */
.img {
  border: 2px dashed #9a9a9a;
  background:
    linear-gradient(to top right, transparent 49%, #c9c9c9 49%, #c9c9c9 51%, transparent 51%),
    linear-gradient(to bottom right, transparent 49%, #c9c9c9 49%, #c9c9c9 51%, transparent 51%),
    #ececea;
  min-height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #595959;
  font-size: 13px;
  text-align: center;
  padding: 8px;
}
.img.tall { min-height: 260px; }

/* Skip link for keyboard users (WCAG 2.4.1 Bypass Blocks) */
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: #333;
  color: #fff;
  padding: 8px 16px;
  text-decoration: none;
  z-index: 100;
  font-size: 14px;
}
.skip-link:focus {
  top: 0;
}

/* Header and navigation */
header.site {
  border-bottom: 3px solid #333;
  background: #fff;
  margin-bottom: 8px;
}
.bar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  justify-content: space-between;
  padding: 10px 16px;
  border-bottom: 1px dashed #bbb;
  font-size: 13px;
  color: #555;
}
.bar a {
  padding: 4px 8px;
  min-height: 24px;
  display: inline-flex;
  align-items: center;
}
a.logo { color: inherit; text-decoration: none; display: inline-block; }
a.logo:hover { background: #e8e8e4; border-style: solid; }
.logo {
  border: 2px dashed #9a9a9a;
  padding: 6px 12px;
  font-weight: 700;
  background: #f0f0ee;
}
nav.main { padding: 10px 16px; }
nav.main ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
nav.main a {
  display: block;
  border: 2px dashed #8a8a8a;
  background: #f7f7f5;
  padding: 7px 12px;
  color: #222;
  text-decoration: none;
  font-size: 14px;
}
nav.main a:hover { background: #e8e8e4; border-style: solid; }
nav.main a.active { background: #333; color: #fff; border-style: solid; }
nav.main a.cta {
  background: #333;
  color: #fff;
  border-style: solid;
  font-weight: 700;
}

/* Buttons inside page bodies */
.btn {
  display: inline-block;
  border: 2px solid #333;
  background: #fff;
  padding: 8px 14px;
  text-decoration: none;
  color: #222;
  font-size: 14px;
  margin: 4px 6px 4px 0;
}
.btn.primary { background: #333; color: #fff; }

/* Focus visible: 3px outline, high contrast on both light and dark backgrounds */
a:focus-visible, .btn:focus-visible, .skip-link:focus-visible {
  outline: 3px solid #012A63;
  outline-offset: 2px;
}
nav.main a.active:focus-visible,
nav.main a.cta:focus-visible,
.btn.primary:focus-visible,
.skip-link:focus-visible {
  outline: 3px solid #fff;
  outline-offset: 2px;
}

/* Grids for card rows */
.cards { display: grid; gap: 12px; }
/* Explicit column counts. auto-fit with 1fr leaves phantom empty tracks at wide
   viewports, which showed up as a zero-width third column. */
.cards.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.cards.three { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (max-width: 720px) {
  .cards.two, .cards.three { grid-template-columns: minmax(0, 1fr); }
}

.note {
  border-left: 4px solid #bbb;
  padding: 8px 12px;
  background: #f0f0ee;
  font-size: 13px;
  color: #555;
  margin: 12px 0;
}

footer.site {
  border-top: 3px solid #333;
  margin-top: 32px;
  padding: 20px 16px;
  font-size: 13px;
  color: #555;
  background: #fff;
}
footer.site a { color: #333; padding: 4px 8px; min-height: 24px; display: inline-flex; align-items: center; }

.url {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 12px;
  color: #666;
  background: #ececea;
  border: 1px dashed #bbb;
  padding: 2px 6px;
}

h1 { font-size: 28px; margin: 8px 0; }
h2 { font-size: 20px; }
h3 { font-size: 16px; }

.option-banner {
  background: #333;
  color: #fff;
  padding: 8px 16px;
  font-size: 13px;
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  align-items: center;
}
.option-banner a { color: #fff; padding: 4px 8px; min-height: 24px; display: inline-flex; align-items: center; }
.option-banner a:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
"""


def _is_current(href: str, here: str, exact: bool = False) -> bool:
    """True when `here` is `href` or sits beneath it.

    Both sides are normalised to a leading and trailing slash, so a child page
    highlights the parent nav item and the homepage does not match everything.
    """
    h = "/" + href.strip("/")
    c = "/" + here.strip("/")
    if h == "/":
        return c == "/"
    if exact:
        return c == h
    return c == h or c.startswith(h + "/")


def _prefix_href(href: str, base: str) -> str:
    """Rewrite one root-absolute href to sit under the base path."""
    href = href if href.startswith("/") else "/" + href
    # Callers sometimes pass a bare tree name ("layout-2"); without the leading
    # slash the result is a relative link that 404s from any subdirectory.
    base = "/" + base.strip("/") if base.strip("/") else ""
    # The project root keeps its trailing slash: "/layout-1" is a dead link on
    # hosts that do not redirect to "/layout-1/".
    return base + href


def prefix(hrefs, base: str):
    """Rewrite root-absolute hrefs to sit under the project's base path.

    Each option is served from its own path (/option-a/, /layout-1/), but the
    page definitions list hrefs from the root (/families/). Without this the nav
    404s on every click, because /families/ does not exist under /option-a/.

    Accepts plain href strings or (label, href, ...) tuples, and returns the
    same shape.
    """
    base = "/" + base.strip("/") if base.strip("/") else ""
    if not base:
        return list(hrefs)
    out = []
    for item in hrefs:
        if isinstance(item, tuple):
            label, href = item[0], item[1]
            out.append((label, _prefix_href(href, base), *item[2:]))
        else:
            out.append(_prefix_href(item, base))
    return out


def page(
    *,
    option: str,
    title: str,
    slug: str,
    nav: list[tuple[str, str]],
    utility: list[tuple[str, str]],
    cta: tuple[str, str] | None,
    body: str,
    option_links: list[tuple[str, str, bool]],
    banner_note: str,
    base: str = "",
) -> str:
    """Render one wireframe page. nav is (label, href) pairs."""
    # Nav hrefs carry a trailing slash; normalise both sides so the current
    # page highlights on subpages, not just the homepage. A child page also
    # highlights its parent, so /our-churches/st-thomas/ marks "Our Churches".
    here = "/" + slug.strip("/")
    if base.strip("/"):
        # nav hrefs are prefixed below, so compare against the prefixed location.
        here = "/" + base.strip("/") + ("" if here == "/" else here)
    # Home first, as best practice. It is the tree root, which every page sits
    # under, so it must match exactly or it would highlight everywhere.
    nav = [("Home", "/")] + list(nav)
    home = _prefix_href("/", base)
    nav = prefix(nav, base)
    utility = prefix(utility, base)
    if cta:
        cta = (cta[0], _prefix_href(cta[1], base))
    # Page bodies are authored with root-absolute hrefs; rewrite them too, or
    # the in-page buttons 404 as well as the navigation.
    body = re.sub(r'href="(\/(?!\/)[^"]*)"', lambda m: f'href="{prefix([m.group(1)], base)[0]}"', body)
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
    options_html = " ".join(
        f'<a href="{h}"{" style=\"font-weight:700\"" if current else ""}>{t}</a>'
        for t, h, current in option_links
    )

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | St Thomas' Trowbridge wireframe (low fidelity)</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>{CSS}</style>
</head>
<body>
<a href="#main-content" class="skip-link">Skip to main content</a>
<div class="option-banner">
  <strong>{option}</strong>
  <span>{banner_note}</span>
  <span style="margin-left:auto">{options_html}</span>
</div>
<header class="site">
  <div class="bar">
    <a class="logo" href="{home}">St Thomas' Trowbridge</a>
    <span>{utility_html}</span>
  </div>
  <nav class="main" aria-label="Main navigation">
    <ul>
      {nav_html}{cta_html}
    </ul>
  </nav>
</header>
<main id="main-content" tabindex="-1">
<div class="wrap">
  <p><span class="url">{"/" + slug.strip("/") + "/" if slug.strip("/") else "/"}</span></p>
{body}
</div>
</main>
<footer class="site">
  <p><strong>The Parochial Church Council of the Parish of St Thomas the Apostle, Trowbridge</strong><br>
  Registered charity number 1132916<br>
  St Thomas Church, York Buildings, Trowbridge BA14 8PT</p>
  <p><a href="/{base}/safeguarding/">Safeguarding</a> · <a href="/{base}/privacy/">Privacy</a> ·
  <a href="/{base}/accessibility/">Accessibility</a> · <a href="/{base}/contact/">Contact</a> ·
  <a href="/{base}/give/">Give</a></p>
  <p>Low-fidelity wireframe. Placement and structure only, not visual design.
  Not for indexing.</p>
</footer>
</body>
</html>
"""


def box(label: str, inner: str, solid: bool = False) -> str:
    cls = "box solid" if solid else "box"
    head = f'<span class="label">{label}</span>' if label else ""
    return f'<div class="{cls}">{head}{inner}</div>'


def img(caption: str, tall: bool = False) -> str:
    return f'<div class="img{" tall" if tall else ""}">{caption}</div>'


def cards(items: list[tuple[str, str, str]], cols: str = "two") -> str:
    inner = "\n".join(
        f'<div class="box"><h3>{t}</h3><p>{d}</p><a class="btn" href="{h}">{cta}</a></div>'
        for t, d, h, cta in items
    )
    return f'<div class="cards {cols}">{inner}</div>'