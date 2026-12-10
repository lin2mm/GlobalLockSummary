import json

with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    gallery = json.load(f)

print(f"Total items in gallery.json: {len(gallery)}")

families = {}
for item in gallery:
    fam = item.get("family", "unknown")
    families[fam] = families.get(fam, 0) + 1

print("\nFamily Distribution (8 Blocks):")
total_fam = 0
for fam, count in sorted(families.items()):
    print(f"  {fam}: {count}")
    total_fam += count

print(f"Sum of family counts: {total_fam}")
