#!/bin/sh
# Builds the site from the test fixtures (one fake Denver page with 22 test listings)
# into a temp folder and checks it, then checks the real build. Nothing here touches public/.
set -e
cd "$(dirname "$0")/.."
OUT="${TMPDIR:-/tmp}/sewerroster-test"
python3 build.py --data tests/fixtures/data --cities tests/fixtures/cities.json --out "$OUT"
python3 scripts/audit.py --out "$OUT" --data tests/fixtures/data --test
node tests/lead.test.mjs
python3 build.py
python3 scripts/audit.py
