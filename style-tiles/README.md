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
