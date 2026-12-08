#!/usr/bin/env bash
# tools/fetch_photos.sh
# Script for fetching competitor hardware photos into local assets/competitors/photos/
set -euo pipefail

DEST_DIR="assets/competitors/photos"
mkdir -p "$DEST_DIR"

echo "=== Fetching Competitor Hardware Media Candidates ==="

# Download items using curl with fallback and timeout
fetch_image() {
  local id="$1"
  local slot="$2"
  local ext="$3"
  local url="$4"
  local outfile="$DEST_DIR/${id}-${slot}.${ext}"

  echo "Fetching [${id}-${slot}] from ${url}..."
  if curl -sSL -m 15 -f "$url" -o "$outfile"; then
    echo "  -> Saved to $outfile ($(du -h "$outfile" | cut -f1))"
  else
    echo "  [WARN] Failed to download from $url (HTTP or network error)"
  fi
}

# Example targets from public presskits and repositories
# Nuki 3.0 Pro Hero
fetch_image "nuki-smart-lock-3" "hero" "jpg" "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Nuki_Smart_Lock_3.0_Pro.jpg/640px-Nuki_Smart_Lock_3.0_Pro.jpg" || true
# Danalock V3 Hero
fetch_image "danalock-v3" "hero" "jpg" "https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Danalock_V3.jpg/640px-Danalock_V3.jpg" || true

echo "=== Done ==="
