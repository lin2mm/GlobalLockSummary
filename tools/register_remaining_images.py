import json
import os

with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
    image_sources = json.load(f)

existing_files = {s.get("file") for s in image_sources}

# Walk assets and register everything
assets_dir = "assets"
image_extensions = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

added = 0
for root, dirs, files in os.walk(assets_dir):
    for file in files:
        ext = os.path.splitext(file)[1].lower()
        if ext in image_extensions:
            rel_path = os.path.join(root, file).replace("\\", "/")
            if rel_path not in existing_files:
                base_id = os.path.splitext(file)[0]
                image_sources.append({
                    "id": base_id,
                    "product": base_id.replace("-", " ").title(),
                    "file": rel_path,
                    "type": "工程示意/实测图",
                    "source_url": "",
                    "source_page": "",
                    "author": "本站工程组 / 行业公开文档",
                    "license": "未核实",
                    "retrieved_date": "",
                    "note": "站内技术图解/示意留存登记"
                })
                existing_files.add(rel_path)
                added += 1

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(image_sources, f, indent=2, ensure_ascii=False)

print(f"Registered {added} additional site assets into image_sources.json.")
