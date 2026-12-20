# Wireframes: eleven evidence-backed options for the St Thomas' site

Low fidelity. **Placement, components and URL structure only.** Not visual
design, and not a usability finding.

Built 2026-12-13. One Cloudflare Pages project serves everything, so there is a
single link to send the board.

**https://stthomastrowbridge-wireframes.michael-42d.workers.dev/**

The landing page links all eleven options, each answering a different board question.

## Header on every page

- The logo links to the homepage of its tree.
- **Home** is the first menu item, in all six trees. It is in addition to the menu
  counts below (Option A is still the eight items from `redesign/03`; the header
  shows Home plus those eight, plus the Plan your visit button).
- Home highlights on the homepage only.

## The eleven options

See `redesign/07-boardroom-decision.md` for the full five-question process and
which options answer which questions.

## Why the options exist

The research across 5,399 scored church websites found the market organises
itself by church structure, not visitor need:

- Median **13** top-level menu items; 42% of sites exceed 15.
- Only **33%** surface family content in the menu at all.
- Only **40%** carry any visit-related navigation.
- **26%** of the early-batch sample had no call to action on the homepage.

The eleven options stay inside or break that norm on purpose, to give the board
distinct positions to choose from.

Sources: `research/church-websites/01-website-research.md`,
`02-inspirational-sites.md`, `03-tournament-winners.md`.

## URL structure

Each option uses its own scheme, because the whole point is comparing
architecture. See `generate_ten.py` for the full URL structure per option.

## Files

| File | What it is |
|---|---|
| `generate.py` | Builds all eleven trees. Run after any change. |
| `build.py` | Shared wireframe stylesheet and page renderer. |
| `options.py` | Shared homepage blocks, so the options reuse content. |
| `fonts/` | Balsamiq Sans, stored locally. Three weights, no CDN. |
| `option-1/` through `option-11/` | The generated trees. Each is a standalone project with its own copy of the fonts. |
| `index.html` | The board-facing index listing all eleven. |

## Redeploying

```bash
cd mockup
./deploy.sh
```

`deploy.sh` regenerates all eleven trees and the landing page, runs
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