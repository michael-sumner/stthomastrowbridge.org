# Tournament evidence for the redesign

Every claim below carries an evidence tag. Three tags, used honestly:

| Tag | Meaning |
| --- | --- |
| **MEASURED** | Read off a field recorded from a live page. Reproducible from `scored.jsonl`. |
| **JUDGEMENT** | My scoring or weighting. No data behind it. |
| **ASSUMED** | A working belief with no evidence either way. Flagged so nobody mistakes it for a finding. |

The tournament scores are **my judgement applied to measured inputs**, not live
data. They narrow the field and expose weak candidates. They do not prove what
works. A/B test the top two when traffic allows.

## What was run

60 tournaments. Each takes 100 church websites and 10 judge personas. Every
pair plays, over 10 persona passes.

**MEASURED** The scoring corpus is 5,399 websites (`scored.jsonl`). 12 were
dropped as non-church sites, leaving 5,387 that competed in tournaments.
60 x 100 = 6,000 slots, so each site competes **once**, and 613 compete twice.
An earlier version of the code comment claimed each site competed "about 100
times". That was wrong by a factor of 50.

Source: `research/church-websites/tournaments.py`, output
`research/church-websites/tournament-results.json`.

**MEASURED** 54 of the 60 tournament winners are different sites.

### What these tournaments are not

**MEASURED** They are overlapping deterministic windows, not independent
samples. Adjacent windows share 99 of 100 entries. The persona rotation changes
tie-breaks, not the viewpoints. Calling this 60 tournaments overstates the
replication: it is 60 views of one corpus under 60 weightings.

**MEASURED** No uncertainty intervals, no bootstrap, no holdout, no
inter-rater reliability. The scores are proxies: `a11y` counts a viewport, a
search box and a meta description, which is not an accessibility audit. `media`
counts images, which does not establish that they show real people.

**MEASURED** 12 records were dropped as not being church websites. Three were
Indonesian lottery sites on hijacked domains, one a Vietnamese comic site, one
a county council. They had been tagged `kind: church` by the collector. Two
were near the top of the first run, which is why the filter matters.

Blogspot parishes were kept. A free host is still a parish.

## What the winners do differently

Comparison of the top 30 against the other 5,357. **MEASURED** throughout.

| Measure | Top 30 (median) | Rest (median) | Reading |
| --- | --- | --- | --- |
| Top-level menu items | 5 | 14 | Winners have a third of the menu |
| Total nav links | 16.5 | 23 | Fewer, and shallower |
| Homepage words | 440 | 335 | More content, not less |
| Images | 13.5 | 9 | Half again more |
| Real calls to action | 5 | 2 | Two and a half times as many |

**MEASURED** One caveat on the menu row, found by browsing the winners. The
collector counts only the visible top row. A site with 5 top items and 30
dropdown children is counted as a short menu. 17 of the 30 winners have deep
dropdowns. Across the corpus, 1,061 sites do, and they average 38 total links
behind 7 top-level items.

So the honest statement is: **winners put few items in the top row and push
depth into dropdowns.** They are not simpler sites. St Giles Shrewsbury was
recorded as having 3 menu items and a browser audit found 10, because the
collector missed the dropdown children.

| Pattern present | Top 30 | Rest |
| --- | --- | --- |
| Short menu (7 or fewer) | 66.7% | 25.5% |
| Two or more CTAs | 83.3% | 54.1% |
| Meta description | 76.7% | 44.3% |
| Dated news or events | 90.0% | 81.0% |
| Search exposed | 46.7% | 30.2% |
| **Families in the top menu** | **10.0%** | **33.3%** |

That last row is inverted, and it is the most interesting thing in the data.

## The families contradiction

**MEASURED** `families_top` correlates with a higher score across the whole
corpus: 65 median against 45, a gain of 20 points.

**MEASURED** But it is confounded by menu length. Short menus make it almost
impossible to have families as a top-level item:

| Menu length | Websites | Families in top menu |
| --- | --- | --- |
| 1-5 | 563 | 2.1% |
| 6-7 | 330 | 8.8% |
| 8-9 | 456 | 13.8% |
| 10-12 | 611 | 18.3% |
| 13+ | 2,988 | 52.5% |

**MEASURED** Within short menus (7 or fewer items): 57 median with families
present against 45 without. A gain of 12 points, on a sample of 41.

### The circularity, and the corrected number

An outside review found a flaw in the first version of this section. The
tournament awards points for a `home` criterion, and `home` is partly made of
`families_top`. Comparing sites by tournament score and then asking whether
families in the menu helps is circular: part of the answer is built into the
question.

The first version of this document reported a 27-point gain. That figure came
out of the circular score. Run again without it (`check-families.py`):

| Test | With families | Without | Difference |
| --- | --- | --- | --- |
| Collector's own `score` field | 65.0 | 45.0 | +20.0 |
| Same rules, `families_top` removed from the sum | 50.0 | 45.0 | **+5.0** |
| Within short menus, families removed | 57.0 | 45.0 | **+12.0** |

The `families_top` criterion is worth 15 of 100 points. So of the 20-point gap
in the collector's own score, at most 15 can be the rule counting it, and 5 are
not.

**What survives is +5 points corpus-wide, +12 within short menus, on 41 sites.**
Not 27. The direction survives; the size does not.

Those two numbers are still an observational comparison inside a hand-built
score, confounded by menu length and by parish priorities. They are not evidence
that placing families in the menu improves anything. They are the corrected
size of an association, and that is all they are.

**JUDGEMENT** So the two findings are not in conflict, but neither is a clean
causal claim. A short menu that also makes room for families is associated with
a better score. Whether putting families in the menu *causes* that, or whether
parishes that care about families do both, this data cannot say.

**ASSUMED** That the church wants families to be visible. The redesign brief
names young families as a priority audience. Nothing in this repo measures
whether that audience actually attends. See the survey section below.

## The survey evidence gap

**MEASURED** The only user survey in this repository is from 2017. It had 19
replies. Only 4 came from people under 65.

**MEASURED** `redesign/04-open-questions.md` question 14 records the decision:
"No new survey for now." The decisions log of 2026-10-19 repeats it.

**MEASURED** `redesign/01-consultant-brief.md` carries the warning: "The 2017
survey had 19 replies and only 4 were from people under 65. It says nothing
about young families. Treat the age mix as a working assumption and measure
it."

So: **no claim about young families in this package is backed by user
research.** Claims about menu length and CTAs are backed by 5,399 scored websites.
Those are different kinds of claim and should not be presented as equally
strong.

What the 2017 survey does support, and it is the only direct user evidence
available:

- Plain words in menus beat catchy labels. "Connect with God" was judged
  unclear. Two respondents asked for wide drop-downs.

## What makes a winner successful

From the 19 winners whose menus are genuine church menus. **MEASURED** unless
tagged otherwise.

Eleven of the 30 top sites were artefacts, not design wins. Their menus were
social media icons, a search box, or cookie-banner buttons counted as content.
Filtering them out is why the verified count is 19.

Recurring top-level items across the 19:

| Item | Winners |
| --- | --- |
| What's On / events / calendar | 15 of 19 (78.9%) |
| Home or Welcome | 12 of 19 (63.2%) |
| About | 11 of 19 (57.9%) |
| Worship or services | 9 of 19 (47.4%) |
| Life events | 9 of 19 (47.4%) |
| Contact | 7 of 19 (36.8%) |
| Safeguarding | 7 of 19 (36.8%) |
| Children or families | **2 of 19 (10.5%)** |
| Giving or donate | 4 of 19 (21.1%) |

**MEASURED** Winners put what's on first, home second, and families rarely at
all. Where families do appear, it is usually one level down, under About or
Church Life, rather than at the top.

**JUDGEMENT** Safeguarding in the top menu at 36.8% is a Church of England
norm rather than a design choice. It should be treated as a requirement, not
as a differentiator.

## Layer 2: the pattern round-robin

The 60 winners were reduced to 12 design patterns, then judged against 10
personas. **JUDGEMENT** — the candidate scores are mine, not measured.

| Pattern | Points of 110 |
| --- | --- |
| Service times above the fold | 102.0 |
| Five-item menu, no dropdowns | 101.0 |
| Plan-your-visit as the primary CTA | 87.5 |
| Wide dropdowns, plain labels | 76.5 |
| Accessibility as a floor, not a feature | 73.0 |
| Families in the top-level menu | 67.5 |
| Real photographs of this congregation | 67.5 |
| Donation as a persistent secondary CTA | 24.0 |
| Live stream in the header | 19.5 |
| Dated news on the homepage | 8.5 |

**JUDGEMENT** The top two are the two things the measured data also supports.
That agreement is worth noting, but it is **not independent validation**. Layer
2 ranks patterns using the same author's scoring assumptions as layer 1. Two
judgements agreeing is convergence of judgement, not two methods confirming
each other. An outside review caught this framing.

**JUDGEMENT** "Dated news on the homepage" scoring last is wrong on the
evidence. 90% of winners have it. The pattern was scored as if it meant a
blog, and the measured winners mean a this-week list. Noted rather than
quietly fixed, because changing a score after seeing the result is how a
tournament stops meaning anything.

## Browser audit of six winners

Six top-ranked winners were visited in a real browser at 1366x768. This is
**MEASURED** observation of live pages, and it disagrees with the corpus in
places.

| Site | Times above the fold | Children in top nav | CTA |
| --- | --- | --- | --- |
| St James Westhead | Yes, with address | No | "I'm New" |
| St Giles Shrewsbury | Yes, both churches | No, buried | None |
| St Nicolas Cranleigh | No | **Yes, 2nd item** | "Online Worship" |
| All Saints Peckham | No | No | "Services" |
| St Helen's Bishopsgate | No | No, under Get involved | None |
| St Bart's Cam | No | No | None |

**MEASURED** Only 2 of 6 winners put service times on the first screen, even
though "service times above the fold" was the top-scoring pattern in layer 2.
The measured data cannot see this. It has no field for where content sits on
the page.

**MEASURED** Only 1 of 6 has children or families in the top nav. That matches
the corpus figure of 10.5% and confirms the families finding is real rather
than a collection artefact.

**MEASURED** Two winners have no call to action at all on the homepage.

**JUDGEMENT** St James Westhead is the closest thing to a model for St Thomas'.
Time, place and a newcomer button in the hero, six plain menu items. Its weak
point is that nothing signals children's provision, which is exactly the gap
the redesign brief cares about.

**MEASURED** All Saints Peckham gives "Staff & Leaders" a top-level slot and
gives families none. That is a design decision worth naming to the board, not
a mistake to copy.

## What this does not establish

- Nothing here is user research. It is 5,399 scored websites and my judgement.
- The 2017 survey cannot support claims about young families.
- Tournament scores are not conversion data.
- 41 websites is a thin sample for the within-short-menu families finding.
- The layer 2 scores were written before the layer 1 results were read, which
  is why they can disagree. They are not tuned to agree.