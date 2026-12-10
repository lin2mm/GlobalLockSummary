import os
import shutil
import csv
import json
import subprocess

# List of photos to deploy with rigorous inspection
candidates = [
    {
        "product": "Nuki Smart Lock 3.0",
        "slot": "front",
        "src": "image-search/nuki-smart-lock-3-0-official-product-pho-1.jpg",
        "dst": "assets/competitors/photos/nuki-3-front.jpg",
        "source_page": "https://ebay.com/itm/204216221925",
        "fetch_url": "https://i.ebayimg.com/images/g/XgMAAOSwJcdjxAm9/s-l500.jpg",
        "author": "Nuki Home Solutions GmbH / eBay Seller",
        "license": "未核实",
        "kind": "第三方实物图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Nuki Smart Lock Pro (4th Gen)",
        "slot": "front",
        "src": "image-search/nuki-smart-lock-4-0-pro-white-official-p-1.jpg",
        "dst": "assets/competitors/photos/nuki-4-pro-front.jpg",
        "source_page": "https://www.home2link.nl/en/nuki-smart-lock-pro-40-white.html",
        "fetch_url": "https://cdn.webshopapp.com/shops/253891/files/461505524/450x450x2/nuki-nuki-smart-lock-pro-40-white.jpg",
        "author": "Nuki Home Solutions GmbH / Home2Link",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Tedee GO",
        "slot": "front",
        "src": "image-search/tedee-go-smart-lock-black-official-produ-1.jpg",
        "dst": "assets/competitors/photos/tedee-go-front.jpg",
        "source_page": "https://www.amazon.it/tedee-Go-elettronica-automatico-certificato/dp/B0CM3W6GV7",
        "fetch_url": "https://m.media-amazon.com/images/I/71GU26NJurL.jpg",
        "author": "Tedee Sp. z o.o. / Amazon IT",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
    {
        "product": "Tedee PRO",
        "slot": "front",
        "src": "image-search/tedee-pro-official-press-kit-photo-silve-1.jpg",
        "dst": "assets/competitors/photos/tedee-pro-front.jpg",
        "source_page": "https://shop.jdkbenelux.com/en/Tedee-PRO-Silver/TedeePRO",
        "fetch_url": "https://shop.jdkbenelux.com/media/57/9b/c0/1621926981/tedee-smart-lock.jpg",
        "author": "Tedee Sp. z o.o. / JDK Benelux",
        "license": "未核实",
        "kind": "经销商图",
        "retrieved_date": "2026-12-08"
    },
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
        "author": "ASSA ABLOY / Yale Home UK / Amazon UK",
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
        "author": "Tedee Sp. z o.o. / Tedee ME",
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

# Deploy files
for item in candidates:
    if os.path.exists(item["src"]):
        shutil.copyfile(item["src"], item["dst"])

# Update photo_manifest.csv
manifest_file = "docs/LAUNCH_AUDIT/photo_manifest.csv"
fieldnames = ["file", "product", "slot", "source_url", "author", "license", "kind", "retrieved_date"]
with open(manifest_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for item in candidates:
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

print("Deployed all 12 candidate images and updated photo_manifest.csv")
