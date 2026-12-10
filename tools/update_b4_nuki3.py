import json
import csv

# 1. Update image_sources.json
with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
    sources = json.load(f)

for s in sources:
    if s.get("id") == "nuki-3-front":
        s["source_name"] = "W+M (Nuki 欧洲官方授权分销商)"
        s["source_url"] = "https://www.wplusm.de/en/product/nuki-electronic-locking-system-smart-lock-3.0-9405/"
        s["license"] = "Distributor Product Packshot"
        s["license_status"] = "distributor"
        s["confidence"] = "B"
        s["note"] = "Nuki 授权分销商高清白底产品包装/实物展示图 (800x600)，替换早期 eBay 卖家刊登"
        s["author"] = "W+M (Nuki 授权分销商)"

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(sources, f, ensure_ascii=False, indent=2)

# 2. Update photo_manifest.csv
rows = []
with open("docs/LAUNCH_AUDIT/photo_manifest.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    for r in reader:
        if r.get("id") == "nuki-3-front":
            r["source_url"] = "https://www.wplusm.de/en/product/nuki-electronic-locking-system-smart-lock-3.0-9405/"
            r["source_type"] = "distributor"
            r["license"] = "Distributor Product Packshot"
            r["confidence"] = "B"
            r["notes"] = "800x600 授权分销商官方实物白底图"
        rows.append(r)

with open("docs/LAUNCH_AUDIT/photo_manifest.csv", "w", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

# 3. Update provenance_map.json
with open("content/catalog/provenance_map.json", "r", encoding="utf-8") as f:
    prov = json.load(f)

for p in prov:
    if p.get("asset_path") == "assets/competitors/photos/nuki-3-front.jpg":
        p["source_url"] = "https://www.wplusm.de/en/product/nuki-electronic-locking-system-smart-lock-3.0-9405/"
        p["source_type"] = "distributor"
        p["provenance"] = "Nuki 欧洲官方授权分销商 W+M 高清实物图"
        p["license_status"] = "distributor"

with open("content/catalog/provenance_map.json", "w", encoding="utf-8") as f:
    json.dump(prov, f, ensure_ascii=False, indent=2)

print("Updated image_sources.json, photo_manifest.csv, and provenance_map.json for Nuki 3.0")
