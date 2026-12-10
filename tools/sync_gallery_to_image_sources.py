import json
import os

with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    gallery = json.load(f)

with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
    image_sources = json.load(f)

existing_ids = {s.get("id") for s in image_sources}
existing_files = {s.get("file") for s in image_sources}

added_count = 0
for item in gallery:
    item_id = item.get("id")
    img_path = item.get("image")
    source_url = item.get("sourceUrl", "")
    
    # Fix nuki ultra etc in existing items
    # Check if item in image_sources
    if item_id and item_id not in existing_ids and img_path:
        norm_file = img_path if img_path.startswith("assets/") else "assets/" + img_path.lstrip("/")
        image_sources.append({
            "id": item_id,
            "product": item.get("name_zh", item.get("name_en", item_id)),
            "file": norm_file,
            "type": item.get("imageType", "官方图" if "official" in norm_file else "实拍"),
            "source_url": source_url if source_url.startswith("http") else "",
            "source_page": source_url if source_url.startswith("http") else "",
            "author": "未知",
            "license": "未核实",
            "retrieved_date": "",
            "note": "从 gallery.json sourceUrl 登记同步"
        })
        existing_ids.add(item_id)
        added_count += 1

# Fix Nuki Ultra or others where source_url contains notes
for s in image_sources:
    url = s.get("source_url", "")
    if url and not url.startswith("http"):
        s["note"] = f"{s.get('note', '')} [原源描述: {url}]".strip()
        s["source_url"] = ""

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(image_sources, f, indent=2, ensure_ascii=False)

print(f"Added {added_count} gallery entries to image_sources.json. Cleaned invalid source_urls.")
