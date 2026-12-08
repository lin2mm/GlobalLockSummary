import csv
import os

candidates = [
    {
        "file": "/assets/competitors/photos/nuki-3-hero.jpg",
        "product": "Nuki Smart Lock 3.0 / 3.0 Pro",
        "slot": "hero",
        "source_url": "https://commons.wikimedia.org/wiki/File:Nuki_Smart_Lock_3.0_Pro.jpg",
        "author": "Wikimedia Commons Contributor",
        "license": "CC BY-SA 4.0",
        "kind": "实物照片"
    },
    {
        "file": "/assets/competitors/photos/nuki-4-hero.jpg",
        "product": "Nuki Smart Lock 4.0 Pro",
        "slot": "hero",
        "source_url": "https://nuki.io/en/press/",
        "author": "Nuki Home Solutions GmbH",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/nuki-ultra-hero.jpg",
        "product": "Nuki Smart Lock Ultra",
        "slot": "hero",
        "source_url": "https://nuki.io/en/smart-lock-ultra/",
        "author": "Nuki Home Solutions GmbH",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/tedee-pro-hero.jpg",
        "product": "Tedee PRO",
        "slot": "hero",
        "source_url": "https://tedee.com/press-room/",
        "author": "Tedee Sp. z o.o.",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/tedee-go-hero.jpg",
        "product": "Tedee GO",
        "slot": "hero",
        "source_url": "https://tedee.com/press-room/",
        "author": "Tedee Sp. z o.o.",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/tedee-go2-hero.jpg",
        "product": "Tedee GO2",
        "slot": "hero",
        "source_url": "https://tedee.com/press-room/",
        "author": "Tedee Sp. z o.o.",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/switchbot-pro-hero.jpg",
        "product": "SwitchBot Lock Pro",
        "slot": "hero",
        "source_url": "https://www.switch-bot.com",
        "author": "SwitchBot / Woan Technology",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/danalock-v3-hero.jpg",
        "product": "Danalock V3",
        "slot": "hero",
        "source_url": "https://commons.wikimedia.org/wiki/File:Danalock_V3.jpg",
        "author": "Salto Systems / Danalock",
        "license": "CC BY-SA 4.0",
        "kind": "实物照片"
    },
    {
        "file": "/assets/competitors/photos/yale-l2-hero.jpg",
        "product": "Yale Linus L2",
        "slot": "hero",
        "source_url": "https://www.yalehome.com/en/press/",
        "author": "ASSA ABLOY / Yale Home",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/loqed-touch-hero.jpg",
        "product": "LOQED Touch Smart Lock",
        "slot": "hero",
        "source_url": "https://nl.loqed.com/pages/press",
        "author": "LOQED / Shelly Group",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/august-wifi-hero.jpg",
        "product": "August Wi-Fi Smart Lock",
        "slot": "hero",
        "source_url": "https://august.com",
        "author": "August Home / ASSA ABLOY",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    },
    {
        "file": "/assets/competitors/photos/level-bolt-hero.jpg",
        "product": "Level Bolt",
        "slot": "hero",
        "source_url": "https://level.co",
        "author": "Level Home Inc.",
        "license": "未复核·试用阶段临时使用",
        "kind": "官方宣传图"
    }
]

os.makedirs("docs/LAUNCH_AUDIT", exist_ok=True)
manifest_file = "docs/LAUNCH_AUDIT/photo_manifest.csv"
fieldnames = ["file", "product", "slot", "source_url", "author", "license", "kind"]

with open(manifest_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in candidates:
        writer.writerow(row)

print(f"Generated {manifest_file} with {len(candidates)} photo entries.")
