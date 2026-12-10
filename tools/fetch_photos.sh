#!/usr/bin/env bash
# tools/fetch_photos.sh
# Competitor photo fetching script: all external URLs removed, pending manual user supply.
set -euo pipefail

DEST_DIR="assets/competitors/photos"
mkdir -p "$DEST_DIR"

echo "=== Competitor Photo Fetcher ==="
echo "All unverified external URLs removed. Please provide verified image files in $DEST_DIR."
echo "Run 'python3 tools/ingest_photos.py' after placing images."
