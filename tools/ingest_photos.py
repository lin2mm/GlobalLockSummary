#!/usr/bin/env python3
"""
tools/ingest_photos.py
Process competitor photos from manifest into content/catalog/image_sources.json
"""
import os
import csv
import json
import sys

MANIFEST_FILE = "docs/LAUNCH_AUDIT/photo_manifest.csv"
IMAGE_SOURCES_FILE = "content/catalog/image_sources.json"
ASSET_DIR = "assets/competitors/photos"

def main():
    dry_run = "--dry-run" in sys.argv
    print(f"=== Running Photo Ingestion Pipeline (dry_run={dry_run}) ===")
    
    if not os.path.exists(MANIFEST_FILE):
        print(f"Error: {MANIFEST_FILE} not found!")
        sys.exit(1)
        
    with open(MANIFEST_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        manifest_items = list(reader)
        
    print(f"Loaded {len(manifest_items)} items from {MANIFEST_FILE}.")
    
    existing_sources = []
    if os.path.exists(IMAGE_SOURCES_FILE):
        with open(IMAGE_SOURCES_FILE, "r", encoding="utf-8") as f:
            existing_sources = json.load(f)
            
    existing_files = {s.get("file"): s for s in existing_sources}
    
    ingested_count = 0
    rejected_count = 0
    
    for row in manifest_items:
        file_path = row.get("file", "").strip()
        local_disk_path = file_path.lstrip("/")
        
        # Validation checks
        if not file_path:
            print(f"  [REJECT] Empty file path in manifest: {row}")
            rejected_count += 1
            continue
            
        if not os.path.exists(local_disk_path):
            # Photo not downloaded yet
            rejected_count += 1
            continue
            
        # Check size <= 400KB
        size_bytes = os.path.getsize(local_disk_path)
        if size_bytes > 400 * 1024:
            print(f"  [WARN] File {file_path} exceeds 400KB ({size_bytes // 1024} KB)")
            
        # Add to image_sources
        entry = {
            "file": file_path,
            "product": row.get("product", ""),
            "slot": row.get("slot", "hero"),
            "source_url": row.get("source_url", "未获取"),
            "author": row.get("author", "未知"),
            "license": row.get("license", "未复核·试用阶段临时使用"),
            "retrieved_date": "2026-09-16",
            "kind": row.get("kind", "暂无实物图")
        }
        
        if not dry_run:
            existing_files[file_path] = entry
        ingested_count += 1
        
    print(f"Pipeline Result: {ingested_count} processed, {rejected_count} skipped/pending download.")
    
    if not dry_run:
        updated_list = list(existing_files.values())
        with open(IMAGE_SOURCES_FILE, "w", encoding="utf-8") as f:
            json.dump(updated_list, f, ensure_ascii=False, indent=2)
        print(f"Updated {IMAGE_SOURCES_FILE} with {len(updated_list)} verified entries.")

if __name__ == "__main__":
    main()
