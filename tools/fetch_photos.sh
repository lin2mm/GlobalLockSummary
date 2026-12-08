#!/usr/bin/env bash
# tools/fetch_photos.sh
# Script for fetching competitor hardware photos into local assets/competitors/photos/
# 注意：以下所有外部 URL 均标明【未联网核实】，由于沙箱环境网络白名单限制，需在具备外网访问权限的设备上运行。
set -euo pipefail

DEST_DIR="assets/competitors/photos"
mkdir -p "$DEST_DIR"

echo "=== Fetching Competitor Hardware Media Candidates (所有外部链接均未联网核实) ==="

fetch_image() {
  local id="$1"
  local slot="$2"
  local ext="$3"
  local url="$4"
  local outfile="$DEST_DIR/${id}-${slot}.${ext}"

  echo "Fetching [${id}-${slot}] from ${url} (未联网核实)..."
  if curl -sSL -m 15 -f "$url" -o "$outfile"; then
    echo "  -> Saved to $outfile ($(du -h "$outfile" | cut -f1))"
  else
    echo "  [WARN] Failed to download from $url (HTTP or network error)"
  fi
}

# 1. Nuki 3.0 Pro Hero - 维基媒体候选 (未联网核实)
fetch_image "nuki-smart-lock-3" "hero" "jpg" "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Nuki_Smart_Lock_3.0_Pro.jpg/640px-Nuki_Smart_Lock_3.0_Pro.jpg" || true

# 2. Danalock V3 Hero - 维基媒体候选 (未联网核实)
fetch_image "danalock-v3" "hero" "jpg" "https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Danalock_V3.jpg/640px-Danalock_V3.jpg" || true

# 3. Tedee PRO Hero - Tedee 媒体包候选 (未联网核实)
fetch_image "tedee-pro" "hero" "jpg" "https://tedee.com/wp-content/uploads/2021/04/tedee-pro-silver.jpg" || true

# 4. SwitchBot Lock Pro Hero - 官方媒体包候选 (未联网核实)
fetch_image "switchbot-lock-pro" "hero" "jpg" "https://switch-bot.com/cdn/shop/files/SwitchBot_Lock_Pro.jpg" || true

# 5. Yale Linus L2 Hero - Yale 官方候选 (未联网核实)
fetch_image "yale-linus-l2" "hero" "jpg" "https://www.yalehome.com/content/dam/yale-home/products/smart-locks/linus-l2.jpg" || true

# 6. August Wi-Fi Smart Lock Hero - August 官方候选 (未联网核实)
fetch_image "august-wifi" "hero" "jpg" "https://august.com/cdn/shop/products/august-wifi-smart-lock.jpg" || true

echo "=== Fetch Completed (请运行 python3 tools/ingest_photos.py 完成入库) ==="
