#!/usr/bin/env python3
"""Score each option tree on measurable UX/UI criteria. Higher is better."""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
TREES = [f"option-{i}" for i in range(1, 11)]

results = {}
for t in TREES:
    base = os.path.join(HERE, t)
    home = open(os.path.join(base, "index.html"), encoding="utf-8").read()
    score = 0
    notes = []

    # Strip CSS/head for content analysis
    body = re.sub(r'<style[^>]*>.*?</style>', '', home, flags=re.S)
    body = re.sub(r'<head[^>]*>.*?</head>', '', body, flags=re.S)

    # 1. Hero CTAs: buttons in first box after <body>
    first_box = body.split('<div class="box', 2)
    hero_html = first_box[1] if len(first_box) > 1 else body[:2000]
    hero_html = hero_html.split('</div>', 1)[0] if '</div>' in hero_html else hero_html
    ctas = len(re.findall(r'class="btn"', hero_html))
    if ctas >= 2: score += 15; notes.append(f"hero CTAs: {ctas}")
    elif ctas == 1: score += 8; notes.append(f"hero CTAs: {ctas} (weak)")
    else: score += 0; notes.append("hero CTAs: 0 (BAD)")

    # 2. Menu length
    nav_m = re.search(r'<nav[^>]*>(.*?)</nav>', home, re.S)
    if nav_m:
        items = re.findall(r'<a[^>]*>', nav_m.group(1))
        n = len(items)
        if 4 <= n <= 8: score += 20; notes.append(f"menu: {n} items (good)")
        elif n <= 10: score += 12; notes.append(f"menu: {n} items (ok)")
        else: score += 4; notes.append(f"menu: {n} items (long)")
    else:
        score += 0; notes.append("menu: not found")

    # 3. Service times above fold (before first img box or in first 2 boxes)
    fold_zone = body[:3000]
    if re.search(r'(9\.00am|11\.00am|Sunday)', fold_zone):
        score += 15; notes.append("times above fold: yes")
    else:
        score += 0; notes.append("times above fold: NO")

    # 4. Families/children in nav
    if nav_m and re.search(r'(famil|child|kid|youth)', nav_m.group(1), re.I):
        score += 15; notes.append("families in nav: yes")
    else:
        score += 5; notes.append("families in nav: no")

    # 5. What's on / calendar in nav
    if nav_m and re.search(r"(what.?s on|calendar|event)", nav_m.group(1), re.I):
        score += 10; notes.append("whats-on in nav: yes")
    else:
        score += 3; notes.append("whats-on in nav: no")

    # 6. Search
    if re.search(r'search', body, re.I):
        score += 5; notes.append("search: yes")
    else:
        score += 0; notes.append("search: NO")

    # 7. Accessibility
    acc = 0
    if re.search(r'lang="en', home): acc += 2
    if 'viewport' in home: acc += 2
    imgs = re.findall(r'<img[^>]*>', home)
    if not imgs or all('alt=' in i for i in imgs): acc += 1
    score += acc; notes.append(f"accessibility: {acc}/5")

    # 8. Content depth
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    if words >= 200: score += 10; notes.append(f"content: {words} words")
    elif words >= 100: score += 5; notes.append(f"content: {words} words (thin)")
    else: score += 0; notes.append(f"content: {words} words (BAD)")

    # 9. Evidence tag
    if 'MEASURED' in home or 'JUDGEMENT' in home: score += 5; notes.append("evidence tag: yes")
    else: score += 0; notes.append("evidence tag: no")

    # 10. Clear h1
    h1 = re.search(r'<h1>([^<]+)</h1>', body)
    if h1 and len(h1.group(1)) > 5: score += 5; notes.append(f"h1: '{h1.group(1)[:40]}'")
    else: score += 0; notes.append("h1: weak/missing")

    results[t] = {"score": score, "notes": notes, "words": words}

for t, r in sorted(results.items(), key=lambda x: -x[1]["score"]):
    print(f"{t}: {r['score']}/100  {'; '.join(r['notes'])}")

best = max(results, key=lambda k: results[k]['score'])
worst = min(results, key=lambda k: results[k]['score'])
print(f"\nBest: {best} ({results[best]['score']})  Worst: {worst} ({results[worst]['score']})")
