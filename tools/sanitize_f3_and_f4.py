import re
import csv
import json
import os

# 1. Update tools/fetch_photos.sh
fetch_sh = """#!/usr/bin/env bash
# tools/fetch_photos.sh
# Competitor photo fetching script: all external URLs removed, pending manual user supply.
set -euo pipefail

DEST_DIR="assets/competitors/photos"
mkdir -p "$DEST_DIR"

echo "=== Competitor Photo Fetcher ==="
echo "All unverified external URLs removed. Please provide verified image files in $DEST_DIR."
echo "Run 'python3 tools/ingest_photos.py' after placing images."
"""
with open("tools/fetch_photos.sh", "w", encoding="utf-8") as f:
    f.write(fetch_sh)

# 2. Update docs/LAUNCH_AUDIT/photo_manifest.csv
manifest_rows = [
    {"file": "/assets/competitors/photos/nuki-3-hero.jpg", "product": "Nuki Smart Lock 3.0", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/nuki-3-pro-hero.jpg", "product": "Nuki Smart Lock 3.0 Pro", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/nuki-4-hero.jpg", "product": "Nuki Smart Lock 4.0 Pro", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/nuki-ultra-hero.jpg", "product": "Nuki Smart Lock Ultra", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/tedee-pro-hero.jpg", "product": "Tedee PRO", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/tedee-go-hero.jpg", "product": "Tedee GO", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/tedee-go2-hero.jpg", "product": "Tedee GO2", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/switchbot-pro-hero.jpg", "product": "SwitchBot Lock Pro", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/danalock-v3-hero.jpg", "product": "Danalock V3", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/yale-l2-hero.jpg", "product": "Yale Linus L2", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/loqed-touch-hero.jpg", "product": "LOQED Touch Smart Lock", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/august-wifi-hero.jpg", "product": "August Wi-Fi Smart Lock", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"},
    {"file": "/assets/competitors/photos/level-bolt-hero.jpg", "product": "Level Bolt", "slot": "hero", "source_url": "来源待用户提供 / 许可未核实", "author": "未知", "license": "未核实", "kind": "暂无实物图"}
]

with open("docs/LAUNCH_AUDIT/photo_manifest.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["file", "product", "slot", "source_url", "author", "license", "kind"])
    writer.writeheader()
    for r in manifest_rows:
        writer.writerow(r)

# 3. Update docs/LAUNCH_AUDIT/photo_candidates.csv
with open("docs/LAUNCH_AUDIT/photo_candidates.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "candidate_url", "author", "license", "has_confidential_mark", "status"])
    writer.writeheader()
    for r in manifest_rows:
        writer.writerow({
            "product": r["product"],
            "candidate_url": "来源待用户提供",
            "author": "未知",
            "license": "未核实",
            "has_confidential_mark": "no",
            "status": "待用户提供"
        })

# 4. Update competitor-image-assets.csv
assets_rows = [
    {
        "asset_id": "asset-nuki-3-hero",
        "brand": "Nuki",
        "product_model": "Smart Lock 3.0",
        "product_generation": "Gen 3",
        "image_type": "hero (产品实物图)",
        "source_page_url": "来源待用户提供",
        "fetch_url": "待用户提供",
        "local_asset_path": "assets/competitors/photos/nuki-3-hero.jpg",
        "source_owner": "未知",
        "license_status": "未核实",
        "attribution": "待定",
        "retrieval_date": "",
        "target_page": "/zh/competitors-nuki-3",
        "caption": "暂无实物图",
        "alt_text": "Nuki Smart Lock 3.0",
        "verification_status": "待用户提供"
    },
    {
        "asset_id": "asset-nuki-3-pro-hero",
        "brand": "Nuki",
        "product_model": "Smart Lock 3.0 Pro",
        "product_generation": "Gen 3",
        "image_type": "hero (产品实物图)",
        "source_page_url": "来源待用户提供",
        "fetch_url": "待用户提供",
        "local_asset_path": "assets/competitors/photos/nuki-3-pro-hero.jpg",
        "source_owner": "未知",
        "license_status": "未核实",
        "attribution": "待定",
        "retrieval_date": "",
        "target_page": "/zh/competitors-nuki-3",
        "caption": "暂无实物图",
        "alt_text": "Nuki Smart Lock 3.0 Pro",
        "verification_status": "待用户提供"
    },
    {
        "asset_id": "asset-nuki-3-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock 3.0",
        "product_generation": "Gen 3",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "本地自绘",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/nuki-3-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-nuki-3",
        "caption": "Nuki 3.0 自绘示意装配结构",
        "alt_text": "Nuki 3.0 schematic exploded assembly diagram",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-nuki-4-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock 4.0 Pro",
        "product_generation": "Gen 4",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "无",
        "fetch_url": "暂无爆炸图",
        "local_asset_path": "",
        "source_owner": "无",
        "license_status": "无",
        "attribution": "无",
        "retrieval_date": "",
        "target_page": "/zh/competitors-nuki-4-pro",
        "caption": "暂无爆炸图",
        "alt_text": "暂无爆炸图",
        "verification_status": "暂无爆炸图"
    },
    {
        "asset_id": "asset-nuki-ultra-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock Ultra",
        "product_generation": "Gen 5",
        "image_type": "exploded (内部结构透视示意图)",
        "source_page_url": "2BH6T012518(来源:fccid.io公开页面,未联网复核,待核)",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/img/fcc/nuki-smart-lock-ultra-internal.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站示意(部件布局为通用假设,未据实物或说明书核对)",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-nuki-smart-lock-ultra",
        "caption": "Nuki Ultra 自绘示意结构",
        "alt_text": "Nuki Ultra internal schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-tedee-pro-exploded",
        "brand": "Tedee",
        "product_model": "Tedee PRO",
        "product_generation": "Gen 2",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "本地自绘",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/tedee-pro-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-tedee-pro",
        "caption": "Tedee PRO 自绘示意结构",
        "alt_text": "Tedee PRO planetary gearbox assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-switchbot-pro-exploded",
        "brand": "SwitchBot",
        "product_model": "SwitchBot Lock Pro",
        "product_generation": "Gen 2",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "2AKXB-W3500000(待核)",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/switchbot-lock-pro-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站示意(部件布局为通用假设,未据实物或说明书核对)",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-switchbot-lock-pro",
        "caption": "SwitchBot Lock Pro 自绘示意结构",
        "alt_text": "SwitchBot Lock Pro assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-loqed-touch-exploded",
        "brand": "LOQED",
        "product_model": "Touch Smart Lock",
        "product_generation": "Gen 1",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "本地自绘",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/loqed-touch-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-loqed-touch",
        "caption": "LOQED Touch 自绘示意结构",
        "alt_text": "LOQED Touch assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-august-wifi-exploded",
        "brand": "August",
        "product_model": "Wi-Fi Smart Lock",
        "product_generation": "Gen 4",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "本地自绘",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/august-wifi-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站示意(部件布局为通用假设,未据实物或说明书核对)",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-august-wifi",
        "caption": "August Wi-Fi 自绘示意结构",
        "alt_text": "August Wi-Fi assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-level-bolt-exploded",
        "brand": "Level",
        "product_model": "Level Bolt",
        "product_generation": "Gen 1",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "未获取",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/level-bolt-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站示意(部件布局为通用假设,未据实物或说明书核对)",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "",
        "target_page": "/zh/competitors-level-bolt",
        "caption": "Level Bolt 自绘示意结构",
        "alt_text": "Level Bolt assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    }
]

with open("docs/LAUNCH_AUDIT/competitor-image-assets.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "asset_id", "brand", "product_model", "product_generation", "image_type",
        "source_page_url", "fetch_url", "local_asset_path", "source_owner",
        "license_status", "attribution", "retrieval_date", "target_page",
        "caption", "alt_text", "verification_status"
    ])
    writer.writeheader()
    for r in assets_rows:
        writer.writerow(r)

# 5. Clean F4: All "据/本站工程示意图(非申报原件)" in image_sources.json and competitor_master.csv
with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
    img_sources = json.load(f)

for s in img_sources:
    # Remove Nuki 4.0 duplicate reference to nuki-3-exploded.svg
    if s.get("product") == "Nuki Smart Lock 4.0 Pro":
        s["kind"] = "暂无爆炸图"
        s["file"] = ""
    lic = s.get("license", "")
    auth = s.get("author", "")
    s["license"] = "本站示意(部件布局为通用假设,未据实物或说明书核对)" if "FCC" in lic or "重绘" in lic else lic
    s["author"] = auth.replace("本站工程示意图(非申报原件) 2BH6T012518", "通用装配假设").replace("本站工程示意图(非申报原件)", "通用装配假设")
    s["retrieved_date"] = ""

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(img_sources, f, ensure_ascii=False, indent=2)

# competitor_master.csv
master_path = "docs/LAUNCH_AUDIT/competitor_master.csv"
if os.path.exists(master_path):
    with open(master_path, "r", encoding="utf-8") as f:
        master_content = f.read()
    master_content = master_content.replace("本站自绘（据 FCC 公开申报资料；授权待统一整理）", "本站示意(部件布局为通用假设,未据实物或说明书核对)")
    master_content = master_content.replace("依据公开申报重绘", "本站示意(部件布局为通用假设,未据实物或说明书核对)")
    with open(master_path, "w", encoding="utf-8") as f:
        f.write(master_content)

print("Sanitization F3 & F4 completed.")
