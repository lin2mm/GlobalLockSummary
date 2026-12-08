import json

with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    gallery = json.load(f)

print(f"Auditing region consistency across {len(gallery)} gallery items...")

mismatches = []
for item in gallery:
    item_id = item.get("id")
    block = item.get("block", "")
    img = item.get("image", "")
    source_url = item.get("sourceUrl", "")

    # Heuristic checks
    if block == "jp-kr" and ("singapore" in img.lower() or "sg-" in img.lower()):
        mismatches.append((item_id, block, img, "JP/KR lock paired with SG image"))
    if block == "na" and ("eu-" in img.lower() or "din" in img.lower()):
        mismatches.append((item_id, block, img, "NA lock paired with EU image"))

print(f"Mismatches found: {len(mismatches)}")
if mismatches:
    for m in mismatches:
        print(" ", m)
else:
    print("  ✓ Zero regional image mismatches detected across gallery items!")
