import shutil
import json

# Replace tiny images
shutil.copyfile("image-search/lockwood-001-deadlatch-installed-high-re-1.jpg", "assets/img/gallery/au-16_real.jpg")
shutil.copyfile("image-search/schlage-l9000-mortise-lock-case-official-1.jpg", "assets/img/gallery/us-schlage-l9000_real.jpg")
shutil.copyfile("image-search/door-latch-strike-gap-clearance-vernier--1.jpg", "assets/img/tools/gap-clearance.jpg")

print("Replaced 3 tiny images with HD assets from image_search.")

# Update gallery.json sourceUrl for AU-16 and US-Schlage
with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    gallery = json.load(f)

for g in gallery:
    if g.get("id") == "AU-16":
        g["sourceUrl"] = "https://goldcoastsmartlocks.com.au/lockwood-001-touch-plus-smart-deadlatch-chrome/"
        g["status"] = "已核实 (高清实态替换)"
    elif "schlage-l9000" in g.get("image", ""):
        g["sourceUrl"] = "https://zensupply.com/schlage-l9000-series-mortise-lock-cases/"
        g["status"] = "已核实 (高清实态替换)"

with open("content/catalog/gallery.json", "w", encoding="utf-8") as f:
    json.dump(gallery, f, indent=2, ensure_ascii=False)

print("Updated gallery.json sourceUrl for AU-16 and Schlage L9000.")
