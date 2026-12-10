# Church website survey — England

List of every Church of England venue website recorded on
[achurchnearyou.com](https://www.achurchnearyou.com/), gathered by sweeping the
site's internal venue-search API over a grid that covers England.

Collected 2026-12-10. **11,960 distinct website URLs** across **20,264 venues**.

## Files

| File | What it is |
| --- | --- |
| `church-websites.tsv` | The result. One row per distinct `website_url`: URL, church name, postcode, achurchnearyou link, lat/lon. |
| `venues.jsonl` | Every venue found (20,264 rows), whether or not it has a website. |
| `grid.py` | Builds the search grid. Emits one JSON line per cell to stdout. |
| `grid.jsonl` | The 508 cells actually queried. |
| `harvest.py` | Fetches every cell, follows pagination, dedupes, writes the TSV and JSONL. |
| `england_boundary.json` | Simplified ONS country boundary (December 2025, BFE, ~0.002° tolerance) used to decide which cells and venues are inside England. |
| **`01-website-research.md`** | **The research output.** Navigation patterns, CTAs, homepage metrics, screenshots of eight sites, and a SWOT for the St Thomas' redesign. |
| `site-analysis.jsonl` | Per-site browser measurements: nav tree, headings, CTA text, word and image counts. 135 records. |
| `screenshots/` | Eight annotated homepages referenced by the research doc. |

## The browser research

`01-website-research.md` is the deliverable. It was produced by navigating 99
church websites in a real browser (Aside) and measuring each one. The pipeline:

```bash
python3 make_batch.py       # split the URL pool into 15 batches of 10
python3 capture_batch.py 000  # run one batch, capture records + screenshots
# ...repeat for 000-014, then:
python3 collect_results.py  # merge session output into site-analysis.jsonl
```

Two constraints shaped this, both learned the hard way:

- **The Aside REPL sandbox is ephemeral.** It only permits writes under
  `~/.aside/u/0/sessions/<id>/`, and that directory is removed when the session
  ends. Records and screenshots therefore travel over **stdout** as
  `REC <json>` and `SHOT <slug> <base64>` lines, which `capture_batch.py` parses.
- **Large scripts drop the connection.** A 60-site script failed repeatedly;
  batches of 10 run reliably in about 30 seconds each.

`analyze.js` is the browser-side script; `make_batch.py` injects a batch's URLs
into it. Filtering out school websites, casino spam and platform-hosted pages
leaves 99 analysed church sites from the 8,396-site pool.

## How the grid works

The API template is:

```
https://www.achurchnearyou.com/api/internal/venues/venue/
  ?name=&filter_geo_lat={lat}&filter_geo_lon={lon}
  &filter_geo_radius=10&postcode=&ordering=filter_geo_distance&limit=500
```

`filter_geo_radius` is in **miles**, matching the site's "find a church" search.
Cells are spaced one search *diameter* apart (10-mile radius → ~0.1448° of
latitude, ~0.2398° of longitude at England's mid-latitude), so neighbouring
circles overlap and no venue is missed between them. A cell is queried only if
its centre falls inside the England boundary; anything outside is dropped.

`limit=500` returns a whole cell in one page for almost every cell — the
densest English cell still fits — so pagination is rarely followed.

## Reproducing

```bash
python3 grid.py > grid.jsonl      # rebuild the search grid
python3 harvest.py                # re-run the sweep (~4 min, 4 workers)
```

`harvest.py` retries 429/5xx with backoff, sends a descriptive `User-Agent`, and
runs four requests at a time with a short pause. The API is a public search
endpoint, not a bulk export: keep the worker count low if you re-run it.

## Known limits

- **Venues with no website are absent from the TSV** by design — the goal was
  website URLs. `venues.jsonl` keeps them, with `website_url: null`.
- **190 rows point at `www.achurchnearyou.com` itself** and **185 at
  facebook.com**; these are the venue's recorded "website" but not an
  independent church site. Filter on host if you want only those.
- **16 venues fell outside the England boundary** and were removed (they sit in
  the Welsh border counties, picked up by overlapping search circles).
- The boundary file is a simplified snapshot; a church within ~200 m of the
  coastline or a border may be classified either way.
- Coverage is whatever achurchnearyou.com holds. It is not a guarantee that
  every English church has an entry, or that every entry is current.