#!/usr/bin/env python3
"""Integrity check over the generated trees. Exits non-zero on any problem.

Looks for what a 200-status check cannot see: self-redirects, relative or dead
links, wrong headings, and navigation that never highlights. Run before deploy.
"""
import os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
TREES = (
    ["option-a", "option-b", "option-c", "layout-1", "layout-2", "layout-3"]
    + [f"option-{i}" for i in range(1, 11)]
)
BAD_HEADINGS = {"Section name", "Whats On", "Kids And Youth", "Children And Youth"}

pages = {}
for t in TREES:
    base = os.path.join(HERE, t)
    for dp, _, fs in os.walk(base):
        if "index.html" in fs:
            rel = os.path.relpath(dp, base)
            url = "/" + t + "/" + ("" if rel == "." else rel + "/")
            pages[url] = open(os.path.join(dp, "index.html"), encoding="utf-8").read()
have = set(pages) | {"/"}

problems = []
for url, h in pages.items():
    if 'http-equiv="refresh"' in h:
        problems.append((url, "meta refresh"))
    if "noindex" not in h:
        problems.append((url, "no noindex"))
    for l in set(re.findall(r'href="([^"]*)"', h)):
        if l.startswith(("mailto:", "tel:", "http")):
            continue
        frag = l.split("#", 1)
        l = frag[0] or url          # "#x" alone means this page
        if len(frag) > 1 and frag[1] and f'id="{frag[1]}"' not in pages.get(l, ""):
            problems.append((url, f"missing anchor #{frag[1]} on {l}"))
        if not l.startswith("/"):
            problems.append((url, f"relative link {l}"))
        elif l not in have:
            problems.append((url, f"dead link {l}"))
    m = re.search(r"<h1>([^<]+)</h1>", h)
    if not m:
        problems.append((url, "no h1"))
    elif m.group(1) in BAD_HEADINGS:
        problems.append((url, f"bad heading {m.group(1)!r}"))
    # Logo links to this tree's homepage, and "Home" is the first menu item.
    tree = "/" + url.split("/")[1] + "/"
    if f'<a class="logo" href="{tree}">' not in h:
        problems.append((url, f"logo does not link to {tree}"))
    first = re.search(r'<nav class="main"[^>]*>\s*<ul>\s*<li><a href="([^"]+)"[^>]*>([^<]*)</a>', h)
    if not first or first.group(2) != "Home" or first.group(1) != tree:
        problems.append((url, "Home is not the first menu item"))
    # Home highlights on the homepage only. It is the root every page sits under.
    home_active = re.search(r'<a href="' + re.escape(tree) + r'" class="active">Home</a>', h) is not None
    if home_active != (url == tree):
        problems.append((url, f"Home active={home_active}, expected {url == tree}"))

    navs = re.findall(r'<li><a href="([^"]+)"', h)  # menu items only; the CTA button is not highlighted
    if any(url == n or url.startswith(n) for n in navs if n.count("/") > 2):
        if h.count('class="active"') != 1:
            problems.append((url, f"active count {h.count('class=\"active\"')}"))

print(f"pages checked: {len(pages)}")
kinds = Counter(re.sub(r"[/\w.-]+$", "", p[1]) or p[1] for p in problems)
print(f"problems: {len(problems)}")
for kind, n in kinds.most_common():
    print(f"  {n:4d}  {kind}")
for p in problems[:12]:
    print("   ", p)
sys.exit(1 if problems else 0)
