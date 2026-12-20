# Wireframes: eleven evidence-backed options for the St Thomas' site

Low fidelity. **Placement, components and URL structure only.** Not visual
design, and not a usability finding.

Built 2026-12-13. One Cloudflare Pages project serves everything, so there is a
single link to send the board.

**https://stthomastrowbridge-wireframes.michael-42d.workers.dev/**

The landing page links two sets:

| Set | Question it answers | Trees |
|---|---|---|
| Navigation | What should the homepage and the menu be? | `/option-a/`, `/option-b/`, `/option-c/` |
| Layout | What does an actual page look like? | `/layout-1/`, `/layout-2/`, `/layout-3/` |

An earlier version used six separate projects, one per tree. Each deployed the
whole folder, so they all served identical content. They were consolidated and
the six old ones deleted on 2026-12-15.

## Header on every page

- The logo links to the homepage of its tree.
- **Home** is the first menu item, in all six trees. It is in addition to the menu
  counts below (Option A is still the eight items from `redesign/03`; the header
  shows Home plus those eight, plus the Plan your visit button).
- Home highlights on the homepage only.

## The three options

### Option A — incremental

The menu proposed in `redesign/03-structure-and-homepage.md`, rebuilt with
**Families** and **Kids and Youth** as separate items (parish decision,
2026-12-12). Plan Your Visit becomes a persistent header button; service time
and address move into the utility bar.

Eight items: Plan Your Visit, Families, Kids and Youth, What's On, Our Churches,
Groups and Care, Weddings Baptisms and Funerals, About Us.

### Option B — radical rethink

The menu stops describing church structure and starts describing the four
questions a visitor arrives with:

- **I'm new here** — replaces "Plan Your Visit". Names the visitor's state, not
  the church's content.
- **Sunday** — what the service is actually like.
- **Family and under-18s** — split by age inside, not by activity.
- **Already part of us** — everything a regular needs, in one place.
- **Plan something** — weddings, baptisms, funerals.

The homepage opens with "Never been? Come on a Sunday." rather than an
introduction to who the parish is.

### Option C — task-first

The homepage asks one question: **are you coming, or are you already here?** Two
large destinations, everything else one click away or in the footer. Four menu
items. Tests whether two is workable when the market median is 13.

## Why B and C exist

The research across 5,399 scored church websites found the market organises
itself by church structure, not visitor need:

- Median **13** top-level menu items; 42% of sites exceed 15.
- Only **33%** surface family content in the menu at all.
- Only **40%** carry any visit-related navigation.
- **26%** of the early-batch sample had no call to action on the homepage.

Option A stays inside that norm with a better menu. B and C break it on purpose.
That is the point of putting them in front of the board.

Sources: `research/church-websites/01-website-research.md`,
`02-inspirational-sites.md`, `03-tournament-winners.md`.

## URL structure

Each option uses its own scheme, because the whole point is comparing
architecture.

| Option | Root | Example subpages |
|---|---|---|
| A | `/` | `/plan-your-visit/`, `/families/`, `/kids-and-youth/`, `/our-churches/st-thomas/` |
| B | `/` | `/im-new/`, `/sunday/`, `/families/`, `/groups/`, `/churches/st-thomas/` |
| C | `/` | `/come/`, `/already/`, `/children/`, `/parish/` |

Shared across all three: `/contact/`, `/news/`, `/give/`, `/safeguarding/`,
`/privacy/`, `/accessibility/`, `/search/`.

## Files

| File | What it is |
|---|---|
| `generate.py` | Builds all three trees. Run after any change. |
| `build.py` | Shared wireframe stylesheet and page renderer. |
| `options.py` | Shared homepage blocks, so the three options reuse content. |
| `fonts/` | Balsamiq Sans, stored locally. Three weights, no CDN. |
| `option-a/`, `option-b/`, `option-c/` | The generated trees. Each is a standalone project with its own copy of the fonts. |
| `index.html` | The board-facing index listing all three. |

## Redeploying

```bash
cd mockup
./deploy.sh
```

`deploy.sh` regenerates all six trees and the landing page, runs
`check_site.py`, stages only the site into `.deploy/`, and runs `wrangler deploy`.
`wrangler.jsonc` points its assets directory at `.deploy/`, so the generator
scripts and this README are not published.

`check_site.py` refuses to deploy a build with self-redirects, dead or relative
links, a wrong heading, a missing anchor target, or a menu that does not
highlight the current page. A 200-status check cannot see any of those.

Do not add redirect stubs. An earlier attempt wrote meta-refresh pages into the
trees themselves and overwrote 45 real pages with pages that redirected to their
own URL, which looped.

## Indexing

Every page carries `noindex,nofollow,noarchive,nosnippet` in its meta tags, a
`googlebot` directive, and an `x-robots-tag` meta. Each project also has a
`_headers` file.

One caveat: the newer Pages API did not apply the `_headers` file to served
responses, so the **meta tags are what actually carry the noindex**. Verified on
the live deployments. If these are ever moved to a host that honours `_headers`,
the header becomes the stronger guarantee.