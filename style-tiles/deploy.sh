#!/usr/bin/env bash
# Build the style tiles (fails on any contrast miss) and deploy them.
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
wrangler deploy
