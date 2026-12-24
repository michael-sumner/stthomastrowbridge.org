# Style tiles

Seven visual directions for the PCC to choose from. Type, colour and interface parts only, no layouts.

- Live: https://stthomastrowbridge-style-tiles.michael-42d.workers.dev/
- Edit: `TILES` in `build.py`, shared parts in `style.css`, reading list in `sources.json`
- Deploy: `./deploy.sh` (rebuilds first, and stops if any text pairing misses WCAG 2.2 AA)

## Garet is not in this repo

Its licence allows use on websites but not redistribution, and this repo is public. Before building, download
Garet from Spacetype and save the two files as `fonts/garet-book.woff2` and `fonts/garet-heavy.woff2`.

With a paid web licence, also add `fonts/garet-bold.woff2` and `fonts/garet-regular.woff2`. The build then
uses them instead of Heavy and Book.

The other fonts are Latin subsets under the SIL Open Font License, served from this site.

## The choice form

`/choose/` posts to `src/worker.js`, which saves to the D1 database `style-tile-choices` (stored in the EU, encrypted
at rest by Cloudflare). Nothing on the web can read answers back. Anyone with access to the Cloudflare account can:

- Read them: `./results.sh`
- Delete them all, once the style is chosen: `wrangler d1 execute style-tile-choices --remote --command "DELETE FROM choices"`
- Set up a new database: `wrangler d1 execute style-tile-choices --remote --file schema.sql`
