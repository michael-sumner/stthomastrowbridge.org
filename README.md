# stthomastrowbridge.org

Local copy and redesign workspace for https://www.stthomastrowbridge.org/ (St Thomas' Church, Trowbridge).

Charity: The Parochial Church Council of the Parish of St Thomas the Apostle, Trowbridge.

## Layout

- `crawl/pages/`: rendered HTML, visible text and link lists for every page crawled on 2026-10-19.
- `crawl/screenshots/`: full-page desktop screenshots.
- `crawl/assets/`: images and public documents linked from the site.
- `crawl/INDEX.md`: page list.
- `research/source/`: church secretary's inputs (observations, requirements, Andrew Palmer proposal, 2017 survey).
- `research/church-websites/`: England-wide sweep of achurchnearyou.com venue websites — 11,960 distinct church website URLs, 5,399 scored, plus three research docs:
  - `01-website-research.md` — navigation patterns, CTAs, homepage metrics, SWOT.
  - `02-inspirational-sites.md` — the top 25 sites doing most things right.
  - `03-tournament-winners.md` — tournament result and the sites to model the redesign on.
- `redesign/`: content and structure plan (scope: content design only, no build).
- `mockup/`: eleven evidence-backed wireframe options for the navigation, deployed to Cloudflare Pages for the board to choose between. See `mockup/README.md`.

## Notes

- Members-only area is out of scope (no longer on the site).
- Kingfisher page (`/our-churches/kingfisher/`) was removed from the live site on 2026-11-30.
- Change requests: raise a GitHub issue (comment on a file line to start one). Do not edit pages directly. The decision log is `redesign/05-decisions-log.md`.
- Status 2026-12-10: urgent edits done on the live site (`redesign/10-urgent-edits.md`). Next: reviewers think about the structure, meet in January, low-fidelity mock-up by end of February 2027.
- Site runs on ChurchEdit. Calendar, room hire and giving pages are the ChurchSuite touchpoints.
- Repo is private: contains named individuals from church documents.
