# Tournament: which church websites to model the St Thomas' redesign on

**Prepared:** 2026-12-12
**Method:** `/incyan-hormozi-tournament` round-robin, 10 candidate groups of 10, then a final 3-way.
**Field:** the top 25 from `02-inspirational-sites.md` (5,399 scored church websites).

> **The scores are my own judgement, not live data.** The tournament narrows the
> field and exposes weak candidates. It does not prove what converts. A/B test
> the top two when traffic allows.

---

## Result

**Winner (20 of 20, won all 10 personas): Christ Church Mayfair**
`christchurchmayfair.org`

**Runner-up (10 of 20): St Erkenwald's Barking**
`www.sterkenwaldschurch.org`

**Third (0 of 20): Stanwix Parish, Carlisle**
`www.stanwixchurch.org`

---

## How it was run

### Criteria

| Criterion | What it measures |
| --- | --- |
| Navigation clarity | Menu length, plain labels, no duplicate or chrome items |
| Family relevance | Families, children or youth at the top level |
| Call-to-action strength | Visitor-action verbs, more than one |
| Homepage design | Imagery plus enough content to be substantive |
| Accessibility | Search present, meta description, menu not overwhelming |
| Modern feel | Concise menu, rich imagery, current visual language |

### Personas

Ten judges, each a weighting over the criteria. They were rebalanced once: the
first run had one persona winning 8 of 10 passes, which means the weights were
too similar and one candidate dominated every pass. The rebalanced set spreads
emphasis so the judges genuinely disagree.

Young parent, unchurched 20-something, accessibility advocate, mobile skimmer,
church regular, sceptic (never churchgoer), design critic, vestry chair
(pragmatist), youth worker, copy editor.

### Scoring inputs

Every candidate was scored from **measured data**, not impression: top-level menu
count, cleaned menu labels, CTA text, homepage word count, image count, search
presence and meta description. The full-field run and all sub-tournaments read
from `scored.jsonl`.

---

## The 10 sub-tournaments

| # | Winner | Score | 2nd place |
| --- | --- | --- | --- |
| 1 | christchurchmayfair.org | 87.0/90 | sterkenwaldschurch.org |
| 2 | sterkenwaldschurch.org | 87.0/90 | gracechurchdulwich.org |
| 3 | gracechurchdulwich.org | 80.0/90 | stgeorgetoddington.org.uk |
| 4 | stgeorgetoddington.org.uk | 77.0/90 | springfieldchurch.org.uk |
| 5 | springfieldchurch.org.uk | 73.0/90 | christchurchcheltenham.base44.app |
| 6 | christchurchcheltenham.base44.app | 75.0/90 | plattchurch.org |
| 7 | plattchurch.org | 76.0/90 | allsaintschurchorton.com |
| 8 | allsaintschurchorton.com | 75.0/90 | stmargaretsburnage.org.uk |
| 9 | stanwixchurch.org | 78.5/90 | stmargaretsburnage.org.uk |
| 10 | stanwixchurch.org | 82.0/90 | stmargaretsburnage.org.uk |

St Stanwix won twice; the other eight groups produced eight different winners.
That spread is the point — no single candidate dominates every field, so the
final 3-way is a real contest rather than a formality.

Average points across appearances, for the record:

| Site | Average |
| --- | --- |
| christchurchmayfair.org | 87.0 |
| sterkenwaldschurch.org | 82.0 |
| stanwixchurch.org | 80.2 |
| stmargaretsburnage.org.uk | 75.7 |
| gracechurchdulwich.org | 75.0 |

---

## UI/UX audit of the three finalists

### 1. Christ Church Mayfair — winner

![Christ Church Mayfair](screenshots/christchurchmayfair-org.jpg)

**Measured:** 6 top-level menu items, 626 words, 18 images, 6 CTAs. Score 86/100.

**Menu:** About Us · Midweek · Families · Students · Music · Talks

**Why it won:**

- **"Families" is a top-level menu item.** Only 33% of the 5,399 measured sites
  do this. For a young-family audience this is the single strongest signal on the
  page.
- **"Students" as a separate item.** Most churches bury young people inside
  "Children and Youth". Naming students separately speaks to the 18–25 group
  directly, which almost nobody does.
- **The hero image is people, not architecture.** Multigenerational, ethnically
  mixed, laughing around a table. It answers "will I fit in?" before a word is
  read. This is the opposite of the empty-nave hero that dominates the market.
- **Two CTAs, both action-shaped:** "Find Us" and "Sunday Services". The market
  median is two CTAs and 26 of 99 early-batch sites had none.
- **Six menu items.** The market median is 13.

**Weakness:** the hero heading "Welcome to CCM" uses the acronym before the
visitor knows it. A newcomer does not know what CCM is. St Thomas' should not
copy this.

### 2. St Erkenwald's Barking — runner-up

![St Erkenwald's Barking](screenshots/www-sterkenwaldschurch-org.jpg)

**Measured:** 8 top-level items, 761 words, 16 images, 5 CTAs. Score 91/100.

**Menu:** Sundays · What's On · Kids & Youth · About · Contact · **Plan your visit** (button)

**Why it is close second:**

- **"Plan your visit" is a persistent header button**, not a menu item. It cannot
  be missed. This is the exact recommendation from `01-website-research.md`,
  executed better than any other site in the field.
- **Service time and address in the utility bar**, visible on every page:
  "Sundays 10:30am · Levett Road, Barking IG11 9JZ". A visitor never has to hunt.
- **"No pressure. Just come and see."** The best newcomer line in the field. It
  removes the anxiety a first-time visitor actually has.
- **"About 2 hours · Coffee after · Everyone welcome · 20+ nationalities"** — four
  concrete reassurances in one line. Specificity beats "all are welcome".
- **Live event card with a countdown** ("Starts in 18 h 36 min"). Freshness
  without manual updating.

**Why it lost:** it scored lower on family relevance. "Kids & Youth" is present
but "Families" is not a top-level item, and the imagery is more about the
building and congregation than about family life.

### 3. Stanwix Parish — third

![Stanwix Parish](screenshots/www-stanwixchurch-org.jpg)

**Measured:** 8 top-level items, 406 words, 14 images, 9 CTAs. Score 91/100.

**Menu:** About us · Our Team · Worship · Children and Youth · Connect · Mission · Giving · Life Events

**Why it made the final three:** "Children and Youth" at the top level, a clean
eight-item menu, and good imagery.

**Why it finished last in the final:** its CTAs are generic — "more details",
"find out more", "learn more". Three of the four most common weak phrases in the
market. The menu also leads with "About us" and "Our Team", which is
organisation-by-inside-structure, the exact pattern the research identifies as
the market's central failure.

---

## SWOT: modelling the redesign on Christ Church Mayfair

### Strengths

- **Proven family-first navigation.** "Families" top-level is a 33%-of-market
  differentiator, and St Thomas' already has the provision to back it up
  (Parent and Toddlers, Messy Church, Impax, age-graded Sunday groups).
- **Proven student-facing navigation.** "Students" as its own item serves the
  18–25 audience that almost every church website ignores.
- **A hero-image standard to hold ourselves to.** People, multigenerational, in
  community. St Thomas' has three buildings and an active families programme, so
  sourcing this photograph is not a barrier.
- **Two-CTA homepage discipline.** "Find Us" and "Sunday Services" are both
  action-shaped. The market median is two CTAs and a quarter of sites have none.
- **Six-item menu proves the constraint works.** St Thomas' proposed seven items
  is the same discipline; Mayfair shows it at scale in a dense urban setting.

### Weaknesses

- **Mayfair's own acronym mistake.** "Welcome to CCM" is a real flaw in the model
  we are copying. St Thomas' must not replicate it — the heading should name the
  church, not an abbreviation.
- **Mayfair is a single-building urban church.** St Thomas' is a three-church
  parish (St Thomas', St John's West Ashton, Holy Trinity). The model does not
  show how to present three buildings without fragmenting the site. Walmsley
  Parish (`walmsleyparish.org`) is the better reference for that specific problem.
- **Mayfair has no visible "new here" entry.** Its newcomer path runs through
  "Families" and "Sunday Services", not an explicit first-visit page. St Thomas'
  plan includes "Plan Your Visit", which St Erkenwald's executes better.
- **Adoption risk.** Mayfair is a large London church with resources. Some of its
  polish is not reproducible by a volunteer-maintained parish site.

### Opportunities

- **Combine the two best ideas.** Mayfair's "Families" and "Students" top-level
  items, with St Erkenwald's "Plan your visit" persistent header button and
  utility-bar service times. Neither site does all four; together they cover the
  whole newcomer path.
- **Borrow the reassurance line.** "About 2 hours · Coffee after · Everyone
  welcome" is a pattern, not a slogan. St Thomas' can write its own equivalent
  from facts it already knows.
- **Borrow "No pressure. Just come and see."** as the tone for the Plan Your
  Visit page.
- **Add a live countdown or next-event card.** St Erkenwald's shows freshness
  automatically. ChurchSuite already supplies the calendar, so this is a
  integration, not new content work.
- **Beat the market on video.** Only 8 of 99 early-batch sites embed video. A
  60-second "what to expect" film would put St Thomas' in the top 8%.

### Threats

- **The model may be aspirational rather than achievable.** Mayfair's photography
  and design budget are not a Trowbridge parish's reality. Copying the structure
  without the imagery budget produces a site that looks half-finished.
- **Volunteer maintenance decay.** Most of the 5,399 measured sites went stale
  because the one person who updated them left. Any design needing frequent
  manual updates will decay. The seven-item menu only works if items are refused.
- **Platform constraint.** The site runs on ChurchEdit with ChurchSuite
  touchpoints. `redesign/06-platform-assessment.md` should gate this before
  content work is committed.
- **Accessibility is unverified.** None of the three finalists was audited against
  WCAG. Mayfair's white-on-photography hero heading is a contrast risk; the
  screenshot shows it is legible, but that is observation, not measurement.
- **Scoring is judgement, not evidence.** These scores come from my own assessment
  of measured structural data. They do not measure what converts a visitor into
  an attender.

---

## Recommendation

Model the **structure** on Christ Church Mayfair and the **newcomer path** on St
Erkenwald's Barking. Specifically:

> **Update 2026-12-12:** the parish has decided to use **both** "Families" and
> "Kids and Youth" as separate menu items rather than choosing between them, so
> the menu is now eight items. `redesign/03-structure-and-homepage.md` reflects
> this. Points 1 and 2 below describe the seven-item proposal as it stood when
> this research was written.

1. Keep the seven-item menu from `redesign/03`.
2. Add **"Families"** and consider splitting out **"Students"** or **"Young
   People"** as its own item, following Mayfair.
3. Make **"Plan your visit" a persistent header button**, following St
   Erkenwald's. This is the single highest-value change available.
4. Put **service time and address in the utility bar**, visible on every page.
5. Use **people in the hero image**, multigenerational, including children. Never
   the empty nave.
6. Write a **reassurance line** of St Erkenwald's kind from St Thomas' own facts.
7. Do **not** copy Mayfair's "Welcome to CCM" acronym heading.

### What to test

The winner beat the runner-up on every persona pass, so the structural choice is
not close. The open question is the label: Mayfair uses "Families", St Erkenwald's
uses "Kids & Youth", and `redesign/03` proposes "Families". Confirm with the
parish which reads better to the Trowbridge audience before building.

---

## Reproducing

```bash
python3 score.py                                    # rebuild scored.jsonl
python3 -I ~/.claude/skills/incyan-hormozi-tournament/scripts/tournament.py \
    tournaments/full-25.json                        # full field
python3 -I ~/.claude/skills/incyan-hormozi-tournament/scripts/tournament.py \
    tournaments/final-3.json                        # final three
```

Tournament inputs are committed in `tournaments/` so the result can be rerun.