import os
import shutil
import csv
import json

photo_mapping = [
    {
        "product": "Nuki Smart Lock Ultra",
        "slot": "front",
        "src": "image-search/nuki-smart-lock-ultra-product-photo-1.webp",
        "dst": "assets/competitors/photos/nuki-smart-lock-ultra-front.webp",
        "source_page": "https://nuki.io/en/products/smart-lock-ultra",
        "fetch_url": "https://media.crystallize.com/nuki-production/24/11/25/13/@3200/nuki_smart_lock_ultra_rings.webp",
        "author": "Nuki Home Solutions GmbH",
        "license": "未核实",
        "kind": "官方图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "SwitchBot Lock Pro",
        "slot": "front",
        "src": "image-search/switchbot-lock-pro-official-product-phot-1.jpg",
        "dst": "assets/competitors/photos/switchbot-lock-pro-front.jpg",
        "source_page": "https://us.switch-bot.com/products/switchbot-lock-pro",
        "fetch_url": "https://us.switch-bot.com/cdn/shop/files/123_2x_f0814198-3992-4972-b1bf-fdc43fabb9f9.webp",
        "author": "Woan Technology (Shenzhen) Co. Ltd.",
        "license": "未核实",
        "kind": "官方图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Yale Linus Smart Lock L2",
        "slot": "front",
        "src": "image-search/yale-linus-smart-lock-l2-official-produc-1.jpg",
        "dst": "assets/competitors/photos/yale-linus-l2-front.jpg",
        "source_page": "https://www.amazon.co.uk/Yale-Keyless-Installation-Real-time-Compatible/dp/B0DC6SKZ72",
        "fetch_url": "https://m.media-amazon.com/images/I/61eeKGFuvfL.jpg",
        "author": "ASSA ABLOY / Yale Home UK",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Tedee PRO",
        "slot": "front",
        "src": "image-search/tedee-pro-smart-lock-official-product-ph-1.jpg",
        "dst": "assets/competitors/photos/tedee-pro-front.jpg",
        "source_page": "https://www.orbitadigital.com/en/access-controls/locks/cerraduras-electricas/52330-tedee-tedee-pro-silver-tedee-pro-smart-lock-for-keyless-door-access-silver-colour.html",
        "fetch_url": "https://www.orbitadigital.com/361471-large_default/tedee-tedee-pro-silver-tedee-pro-smart-lock-for-keyless-door-access-silver-colour.jpg",
        "author": "Tedee Sp. z o.o. / Orbita Digital",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "August Wi-Fi Smart Lock (4th Gen)",
        "slot": "front",
        "src": "image-search/august-wi-fi-smart-lock-4th-gen-official-1.webp",
        "dst": "assets/competitors/photos/august-wifi-front.webp",
        "source_page": "https://www.newegg.com/august-home-aug-sl05-m01-s01-wifi/p/N82E16881494001",
        "fetch_url": "https://c1.neweggimages.com/productimage/nb640/81-494-001-01.jpg",
        "author": "August Home Inc. / Newegg",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Tedee GO2",
        "slot": "front",
        "src": "image-search/tedee-go2-smart-lock-official-product-ph-1.png",
        "dst": "assets/competitors/photos/tedee-go2-front.png",
        "source_page": "https://tedee.me/products/tedee-go",
        "fetch_url": "https://tedee.me/cdn/shop/files/Silver_GO_1.png",
        "author": "Tedee Sp. z o.o.",
        "license": "未核实",
        "kind": "官方图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Danalock V3",
        "slot": "front",
        "src": "image-search/danalock-v3-smart-lock-official-product--1.jpg",
        "dst": "assets/competitors/photos/danalock-v3-front.jpg",
        "source_page": "https://www.smarthomegadgets.shop/products/danalock-v3-smart-lock-bluetooth",
        "fetch_url": "https://www.smarthomegadgets.shop/cdn/shop/products/DANALOCK_V3_SMART_LOCK_-_BLUETOOTH_580x.jpg",
        "author": "Danalock ApS / SmartHomeGadgets",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Level Bolt",
        "slot": "front",
        "src": "image-search/level-bolt-smart-lock-official-product-p-1.jpg",
        "dst": "assets/competitors/photos/level-bolt-front.jpg",
        "source_page": "https://www.amazon.com/Level-Bolt-Smart-Deadbolt-Lock/dp/B086VQ37W4",
        "fetch_url": "https://m.media-amazon.com/images/I/31N36tOyL0L.jpg",
        "author": "Level Home Inc. / Amazon",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "LOQED Touch",
        "slot": "front",
        "src": "image-search/loqed-touch-smart-lock-official-product--1.jpg",
        "dst": "assets/competitors/photos/loqed-touch-front.jpg",
        "source_page": "https://loqed.com/en/product/loqed-touch-smart-lock-black-edition/",
        "fetch_url": "https://loqed.com/wp-content/uploads/2022/10/16.-Packaging-exterior-black.jpg",
        "author": "LOQED B.V.",
        "license": "未核实",
        "kind": "官方图",
        "retrieved_date": "2026-12-08"
    }
]

os.makedirs("assets/competitors/photos", exist_ok=True)

deployed = 0
for item in photo_mapping:
    if os.path.exists(item["src"]):
        shutil.copyfile(item["src"], item["dst"])
        deployed += 1

print(f"Deployed {deployed} authentic photos to assets/competitors/photos/")

# Update photo_manifest.csv
manifest_file = "docs/LAUNCH_AUDIT/photo_manifest.csv"
fieldnames = ["file", "product", "slot", "source_url", "author", "license", "kind", "retrieved_date"]
with open(manifest_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for item in photo_mapping:
        writer.writerow({
            "file": item["dst"],
            "product": item["product"],
            "slot": item["slot"],
            "source_url": item["source_page"],
            "author": item["author"],
            "license": item["license"],
            "kind": item["kind"],
            "retrieved_date": item["retrieved_date"]
        })

print(f"Updated {manifest_file}")
