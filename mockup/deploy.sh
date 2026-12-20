#!/usr/bin/env bash
# Rebuild all six trees and deploy them as ONE Cloudflare Pages project.
#
# Usage: ./deploy.sh
#
# Stages only the site (index, six trees, fonts) into .deploy/ and deploys that,
# so the generator scripts and README are not published alongside the wireframes.
set -euo pipefail

PROJECT="stthomastrowbridge-wireframes"
cd "$(dirname "$0")"

rm -rf option-a option-b option-c layout-1 layout-2 layout-3 index.html
rm -rf option-1 option-2 option-3 option-4 option-5 option-6 option-7 option-8 option-9 option-10 option-11
python3 generate.py
python3 generate_layouts.py
python3 generate_ten.py
python3 generate_index.py
rm -rf __pycache__

# Refuse to deploy a broken build: self-redirects, dead or relative links, bad headings.
python3 check_site.py
rm -rf __pycache__

rm -rf .deploy
mkdir .deploy
cp -R index.html fonts option-a option-b option-c layout-1 layout-2 layout-3 .deploy/
cp -R option-1 option-2 option-3 option-4 option-5 option-6 option-7 option-8 option-9 option-10 option-11 .deploy/

# wrangler.jsonc points its assets directory at .deploy/, so deploy from here.
wrangler deploy
echo "https://$PROJECT.michael-42d.workers.dev/"
