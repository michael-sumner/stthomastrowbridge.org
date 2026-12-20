#!/usr/bin/env python3
"""Run the full England sweep unattended.

Walks the whole URL pool in batches of BATCH_SIZE, driving each batch through
the Aside REPL, capturing records and screenshots over stdout, and appending to
site-analysis.jsonl. Resumes where it stopped: any URL already present in the
analysis file is skipped, so the script can be interrupted and restarted.

Usage:
  python3 run_all.py                # sweep everything remaining
  python3 run_all.py --limit 200    # sweep 200 more sites, then stop
  python3 run_all.py --shots 0      # no screenshots (faster, smaller)

Screenshots are capped at SHOT_BUDGET across the whole run: a full-page image
per site would produce gigabytes, and the research only needs a few dozen.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = "/private/tmp/claude-501/s/075748988471/scratchpad"
POOL = os.path.join(SCRATCH, "all_urls.json")
ANALYZE = os.path.join(HERE, "analyze.js")
OUT_JSONL = os.path.join(HERE, "site-analysis.jsonl")
OUT_SHOTS = os.path.join(HERE, "screenshots")
PROGRESS = os.path.join(HERE, "run-progress.json")

BATCH_SIZE = 25
BATCH_TIMEOUT = 300
MAX_RETRIES = 3
SHOT_BUDGET = 120
# Sites that are obviously not independent church websites; skipping them saves
# a browser round-trip each.
SKIP_HOST = re.compile(
    r"(achurchnearyou|acny\.uk|facebook|instagram|twitter|x\.com|youtube|"
    r"yelp|tripadvisor|google\.|goo\.gl|bit\.ly|linktr\.ee|wordpress\.com|"
    r"weebly|wixsite|squarespace|godaddysites|networksolution)",
    re.I,
)


def parse_pause(spec: str) -> tuple[float | None, float | None]:
    """Parse an HH:MM-HH:MM idle window into local-time floats.

    Returns (None, None) when no window is set. A window that crosses midnight
    (23:00-02:00) is handled by comparing against both ends.
    """
    if not spec:
        return None, None
    try:
        start_s, end_s = spec.split("-")
        to_secs = lambda t: (  # noqa: E731
            int(t.split(":")[0]) * 3600 + int(t.split(":")[1]) * 60
        )
        return to_secs(start_s), to_secs(end_s)
    except (ValueError, IndexError):
        print(f"unrecognised --pause {spec!r}; ignoring", file=sys.stderr)
        return None, None


def in_pause(now: float, start: float | None, end: float | None) -> bool:
    """True when `now` (seconds since local midnight) falls in the window."""
    if start is None or end is None:
        return False
    if start <= end:
        return start <= now < end
    return now >= start or now < end  # window crosses midnight


def wait_outside_pause(
    start: float | None, end: float | None, poll: float
) -> None:
    """Block until the idle window has passed."""
    if start is None or end is None:
        return
    while in_pause(time.time() % 86400, start, end):
        now = time.time() % 86400
        # Seconds until the window ends, for the log line.
        remaining = (end - now) % 86400
        print(
            f"  idle: internet outage window, resuming in {remaining / 3600:.1f}h",
            flush=True,
        )
        time.sleep(min(poll * 60, max(60.0, remaining)))


def load_done() -> set[str]:
    """URLs already analysed, so a restart resumes instead of repeating."""
    done = set()
    if os.path.exists(OUT_JSONL):
        with open(OUT_JSONL, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if rec.get("ok") and rec.get("url"):
                    done.add(norm_url(rec["url"]))
    return done


def norm_url(url: str) -> str:
    """Canonical key for resume checks.

    Three drifts make the same site look different between the pool and the
    recorded output, and comparing raw strings re-sweeps thousands of sites:

    - case: `http://CliffeChurch.co.uk` (pool) vs `http://cliffechurch.co.uk/`
    - scheme: the pool lists `http://5churches.co.uk`, the browser records
      `https://5churches.co.uk/` after a redirect
    - trailing slash

    Scheme is dropped because a redirect means both names are the same destination;
    keeping it would re-sweep every site that upgraded to HTTPS.
    """
    url = (url or "").strip()
    if "://" not in url:
        return url.lower()
    _, rest = url.split("://", 1)
    host, _, path = rest.partition("/")
    host = host.lower()
    # `www.` is the same site for this purpose: the pool lists the bare host, the
    # browser records whatever the site redirects to.
    if host.startswith("www."):
        host = host[4:]
    path = "/" + path.strip("/")
    return f"{host}{path}".rstrip("/") or host


def load_progress() -> dict:
    if os.path.exists(PROGRESS):
        with open(PROGRESS, encoding="utf-8") as fh:
            return json.load(fh)
    return {"shots_taken": 0}


def save_progress(state: dict) -> None:
    with open(PROGRESS, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2)


def write_batch(index: int, urls: list[str], shot_every: int) -> str:
    """Materialise one batch script; analyze.js reads URLS/SHOT_EVERY/TAG."""
    with open(ANALYZE, encoding="utf-8") as fh:
        template = fh.read()
    script = (
        f"globalThis.URLS={json.dumps(urls)};\n"
        f"globalThis.SHOT_EVERY={shot_every};\n"
        f"globalThis.TAG={index};\n" + template
    )
    path = os.path.join(SCRATCH, f"batch_{index:05d}.js")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(script)
    return path


def run_batch(path: str, index: int) -> tuple[list[dict], list[tuple[str, bytes]]]:
    """Run one batch through Aside and parse its stdout records and shots."""
    proc = subprocess.run(
        ["aside", "repl", "--agent", "claude-code", "--title", f"church sweep {index}"],
        stdin=open(path, encoding="utf-8"),
        capture_output=True,
        text=True,
        timeout=BATCH_TIMEOUT,
    )
    output = proc.stdout + proc.stderr
    records: list[dict] = []
    shots: list[tuple[str, bytes]] = []
    for line in output.splitlines():
        if line.startswith("REC "):
            try:
                records.extend(json.loads(line[4:]))
            except json.JSONDecodeError:
                continue
        elif line.startswith("SHOT "):
            parts = line[5:].split(" ", 1)
            if len(parts) != 2:
                continue
            try:
                shots.append((parts[0], base64.b64decode(parts[1])))
            except Exception:  # noqa: BLE001 - corrupt shot, skip it
                continue
    return records, shots


def append_records(records: list[dict]) -> None:
    """Merge into the analysis file, keeping every record already there.

    Keyed on norm_url, not the raw URL: the browser reports the URL it ended on
    after redirects, so a record for `http://example.co.uk` can come back as
    `https://www.example.co.uk/`. Keying on the raw string meant each batch
    rewrote the file with only its own 25 records, discarding everything before
    it — the sweep appeared to succeed while the dataset shrank.
    """
    existing: dict[str, dict] = {}
    if os.path.exists(OUT_JSONL):
        with open(OUT_JSONL, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                existing[norm_url(rec.get("url", ""))] = rec
    for rec in records:
        existing[norm_url(rec.get("url", ""))] = rec
    tmp = OUT_JSONL + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        for url in sorted(existing):
            fh.write(json.dumps(existing[url], ensure_ascii=False) + "\n")
    os.replace(tmp, OUT_JSONL)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="max new sites this run")
    ap.add_argument("--shots", type=int, default=SHOT_BUDGET, help="total screenshots to take")
    ap.add_argument("--sleep", type=float, default=3.0, help="pause between batches")
    ap.add_argument(
        "--pause",
        default="",
        help="idle window HH:MM-HH:MM in local time, e.g. 17:00-18:30",
    )
    args = ap.parse_args()

    if not os.path.exists(POOL):
        print(f"missing {POOL}", file=sys.stderr)
        return 1
    os.makedirs(OUT_SHOTS, exist_ok=True)

    with open(POOL, encoding="utf-8") as fh:
        pool = json.load(fh)

    done = load_done()
    state = load_progress()
    # --shots is the budget for THIS run, not a lifetime total: reset the
    # counter so a restart is not left with a negative budget.
    state["shots_taken"] = 0
    shot_budget = args.shots

    remaining = [
        u
        for u in pool
        if norm_url(u) not in done and not SKIP_HOST.search(u)
    ]
    if args.limit:
        remaining = remaining[: args.limit]

    print(
        f"pool {len(pool)}, already done {len(done)}, "
        f"remaining {len(remaining)}, shot budget {shot_budget - state['shots_taken']}",
        flush=True,
    )
    if not remaining:
        print("nothing left to do")
        return 0

    batches = [
        remaining[i : i + BATCH_SIZE] for i in range(0, len(remaining), BATCH_SIZE)
    ]
    ok_batches = 0
    fail_batches = 0

    # Idle window: the machine loses internet during this period, so stop
    # requesting rather than burning retries. The sweep resumes afterwards from
    # wherever it got to, because completed URLs are recorded.
    pause_start, pause_end = parse_pause(args.pause)
    if pause_start is not None:
        print(
            f"pause window {args.pause}; the sweep will idle through it",
            flush=True,
        )

    for n, batch in enumerate(batches):
        wait_outside_pause(pause_start, pause_end, args.sleep)

        # Screenshots: spread the remaining budget across the batches left, so
        # the last batch is not left with none.
        shots_left = max(0, shot_budget - state["shots_taken"])
        batches_left = len(batches) - n
        per_batch = shots_left // max(1, batches_left)
        shot_every = 0 if per_batch <= 0 else max(1, BATCH_SIZE // per_batch)
        shot_every = min(shot_every, BATCH_SIZE)

        path = write_batch(n, batch, shot_every)
        records: list[dict] = []
        shots: list[tuple[str, bytes]] = []

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                records, shots = run_batch(path, n)
                if records:
                    break
            except subprocess.TimeoutExpired:
                print(f"  batch {n}: timeout (attempt {attempt})", flush=True)
            except Exception as exc:  # noqa: BLE001 - keep the sweep alive
                print(f"  batch {n}: {exc} (attempt {attempt})", flush=True)
            time.sleep(10 * attempt)

        if records:
            append_records(records)
            for slug, data in shots[: max(0, shot_budget - state["shots_taken"])]:
                with open(os.path.join(OUT_SHOTS, f"{slug}.jpg"), "wb") as fh:
                    fh.write(data)
                state["shots_taken"] += 1
            ok_batches += 1
            good = sum(1 for r in records if r.get("ok"))
            print(
                f"batch {n}: {good}/{len(records)} sites "
                f"(total {len(done) + sum(len(b) for b in batches[: n + 1])})",
                flush=True,
            )
        else:
            fail_batches += 1
            print(f"batch {n}: FAILED after {MAX_RETRIES} attempts", flush=True)

        save_progress(state)
        # Remove the batch script: thousands of them would litter the scratchpad.
        try:
            os.remove(path)
        except OSError:
            pass
        time.sleep(args.sleep)

    print(
        f"done: {ok_batches} batches ok, {fail_batches} failed, "
        f"{state['shots_taken']} screenshots",
        flush=True,
    )
    return 0 if fail_batches == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())