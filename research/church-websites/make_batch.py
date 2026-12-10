#!/usr/bin/env python3
"""Split the church-site URL pool into small batches for aside repl.

Large scripts make the Aside REPL drop its connection part-way through, so each
batch is generated as a standalone script covering a slice of the pool. Run each
with:

    aside repl --agent claude-code --title "church nav" < batch_NN.js

Results land in the REPL session directory; copy_batch.py moves them into the
repo. Batches are independent, so a failed one can be re-run on its own.
"""

from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = "/private/tmp/claude-501/s/075748988471/scratchpad"
ANALYZE = os.path.join(HERE, "analyze.js")

BATCH_SIZE = 10
SHOT_EVERY = 2
# 150 sites is enough for navigation-pattern statistics; the pool is 8,396.
MAX_SITES = 150


def main() -> int:
    pool_path = os.path.join(SCRATCH, "all_urls.json")
    if not os.path.exists(pool_path):
        print(f"missing {pool_path}", file=sys.stderr)
        return 1

    with open(pool_path, encoding="utf-8") as fh:
        urls = json.load(fh)

    with open(ANALYZE, encoding="utf-8") as fh:
        template = fh.read()

    os.makedirs(SCRATCH, exist_ok=True)
    urls = urls[:MAX_SITES]
    batches = [urls[i : i + BATCH_SIZE] for i in range(0, len(urls), BATCH_SIZE)]

    for n, batch in enumerate(batches):
        script = (
            f"globalThis.URLS={json.dumps(batch)};\n"
            f"globalThis.SHOT_EVERY={SHOT_EVERY};\n"
            f"globalThis.TAG={n};\n" + template
        )
        path = os.path.join(SCRATCH, f"batch_{n:03d}.js")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(script)

    print(f"{len(batches)} batches of up to {BATCH_SIZE} sites ({len(urls)} total)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())