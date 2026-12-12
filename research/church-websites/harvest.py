#!/usr/bin/env python3
"""Harvest every achurchnearyou.com venue website_url in England.

Reads the search grid produced by grid.py, fetches each cell's JSON, follows
pagination, and writes one row per distinct church website to a TSV plus a
JSONL of the full venue records.

Be polite: the API is a public search endpoint, not a bulk export. Requests run
with a bounded thread pool and a pause between batches; retry with backoff on
429/5xx.
"""

from __future__ import annotations

import json
import os
import sys
import time
import ssl
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
GRID = os.path.join(HERE, "grid.jsonl")

USER_AGENT = (
    "stthomastrowbridge-org-research/1.0 "
    "(church website survey; contact via the repo owner)"
)
WORKERS = 4
PAUSE_SECONDS = 0.25
MAX_ATTEMPTS = 4
TIMEOUT = 45

# macOS' system Python ships without a CA bundle, so use the system one. Small
# parish sites also frequently have expired or self-signed certificates; this is
# a read-only public-directory sweep, so verification is off rather than dropping
# sites from the survey because of a certificate problem.
SSL_CONTEXT = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
SSL_CONTEXT.check_hostname = False
SSL_CONTEXT.verify_mode = ssl.CERT_NONE


def fetch(url: str) -> dict:
    """GET a JSON page, retrying on transient failures."""
    last_error = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(
                request, timeout=TIMEOUT, context=SSL_CONTEXT
            ) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code < 500 and exc.code != 429:
                raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = exc
        time.sleep(min(2 ** attempt, 15))
    raise RuntimeError(f"failed after {MAX_ATTEMPTS} attempts: {url} ({last_error})")


def cell_pages(url: str) -> list[dict]:
    """Fetch every page of one grid cell, following `next`."""
    venues = []
    page_url = url
    while page_url:
        doc = fetch(page_url)
        venues.extend(doc.get("results", []))
        page_url = doc.get("next")
    return venues


def normalise(url: str) -> str:
    """Trim and drop a trailing slash so duplicates collapse."""
    return url.strip().rstrip("/")


def main() -> int:
    if not os.path.exists(GRID):
        print(f"missing {GRID}; run grid.py first", file=sys.stderr)
        return 1

    with open(GRID, encoding="utf-8") as fh:
        cells = [json.loads(line) for line in fh if line.strip()]

    venues: dict[int, dict] = {}
    websites: dict[str, dict] = {}
    errors: list[str] = []
    done = 0
    lock = threading.Lock()

    def run(cell: dict) -> tuple[dict, list[dict] | None, str | None]:
        try:
            return cell, cell_pages(cell["url"]), None
        except Exception as exc:  # noqa: BLE001 - record and continue
            return cell, None, f"{cell['url']}: {exc}"

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(run, cell) for cell in cells]
        for future in as_completed(futures):
            cell, found, error = future.result()
            done += 1
            if error:
                with lock:
                    errors.append(error)
                continue
            for venue in found:
                vid = venue.get("id")
                if vid is not None:
                    venues[vid] = venue
                site = normalise(venue.get("website_url") or "")
                if site:
                    existing = websites.get(site)
                    if existing is None:
                        websites[site] = venue
            if done % 25 == 0:
                print(
                    f"  {done}/{len(cells)} cells, {len(venues)} venues, "
                    f"{len(websites)} websites",
                    file=sys.stderr,
                )
            time.sleep(PAUSE_SECONDS)

    print(
        f"cells={len(cells)} venues={len(venues)} websites={len(websites)}",
        file=sys.stderr,
    )

    with open(os.path.join(HERE, "church-websites.tsv"), "w", encoding="utf-8") as fh:
        fh.write("website_url\tname\tpostcode\tacny_url\tlat\tlon\n")
        for site in sorted(websites):
            venue = websites[site]
            fh.write(
                "\t".join(
                    [
                        site,
                        (venue.get("name") or "").replace("\t", " "),
                        (venue.get("postcode") or "").replace("\t", " "),
                        f"https://www.achurchnearyou.com{venue.get('acny_url') or ''}",
                        str(venue.get("lat") or ""),
                        str(venue.get("lon") or ""),
                    ]
                )
                + "\n"
            )

    with open(os.path.join(HERE, "venues.jsonl"), "w", encoding="utf-8") as fh:
        for vid in sorted(venues):
            record = {
                "id": vid,
                "name": venues[vid].get("name"),
                "postcode": venues[vid].get("postcode"),
                "website_url": venues[vid].get("website_url"),
                "is_church": venues[vid].get("is_church"),
                "lat": venues[vid].get("lat"),
                "lon": venues[vid].get("lon"),
            }
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    if errors:
        print(f"{len(errors)} cells failed:", file=sys.stderr)
        for line in errors[:20]:
            print("  " + line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())