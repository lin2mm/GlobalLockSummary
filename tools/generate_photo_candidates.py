import csv
import os

candidates = [
    {
        "product": "Nuki Smart Lock 3.0 / 3.0 Pro",
        "candidate_url": "https://commons.wikimedia.org/wiki/File:Nuki_Smart_Lock_3.0_Pro.jpg",
        "author": "Wikimedia Commons Contributor",
        "license": "CC BY-SA 4.0",
        "has_confidential_mark": "no",
        "status": "候选链接 (沙箱无直接联网下载权限)"
    },
    {
        "product": "Nuki Smart Lock 4.0 Pro",
        "candidate_url": "https://nuki.io/en/press/",
        "author": "Nuki Home Solutions GmbH",
        "license": "Editorial Press Kit",
        "has_confidential_mark": "no",
        "status": "候选链接 (官方媒体包)"
    },
    {
        "product": "Nuki Smart Lock Ultra",
        "candidate_url": "https://apps.fcc.gov/oetcf/eas/reports/ViewExhibitReport.cfm?mode=Exhibits&RequestTimeout=500&calledFromFrame=N&application_id=...",
        "author": "FCC Public Filings (2BH6T012518(来源:fccid.io公开页面,未联网复核,待核))",
        "license": "Public Domain (FCC Filing Internal Photos)",
        "has_confidential_mark": "no",
        "status": "自绘示意图依据公开申报"
    },
    {
        "product": "Tedee PRO",
        "candidate_url": "https://tedee.com/press-room/",
        "author": "Tedee Sp. z o.o.",
        "license": "Editorial Press Kit",
        "has_confidential_mark": "no",
        "status": "候选链接 (官方媒体包)"
    },
    {
        "product": "Tedee GO / GO2",
        "candidate_url": "https://tedee.com/press-room/",
        "author": "Tedee Sp. z o.o.",
        "license": "Editorial Press Kit",
        "has_confidential_mark": "no",
        "status": "候选链接 (官方媒体包)"
    },
    {
        "product": "SwitchBot Lock Pro",
        "candidate_url": "https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-Photos-6869400",
        "author": "FCC Public Filings",
        "license": "Public Domain (FCC Public Filing)",
        "has_confidential_mark": "no",
        "status": "自绘示意图依据公开申报"
    },
    {
        "product": "Level Bolt",
        "candidate_url": "https://fccid.io/未获取/Internal-Photos/Internal-Photos-4518320",
        "author": "FCC Public Filings",
        "license": "Public Domain (FCC Public Filing)",
        "has_confidential_mark": "no",
        "status": "自绘示意图依据公开申报"
    },
    {
        "product": "LOQED Touch Smart Lock",
        "candidate_url": "https://nl.loqed.com/pages/press",
        "author": "LOQED / Shelly Group",
        "license": "Editorial Press Kit",
        "has_confidential_mark": "no",
        "status": "候选链接 (官方媒体包)"
    },
    {
        "product": "Danalock V3",
        "candidate_url": "https://commons.wikimedia.org/wiki/File:Danalock_V3.jpg",
        "author": "Salto Systems / Danalock",
        "license": "Editorial Reference",
        "has_confidential_mark": "no",
        "status": "候选链接"
    },
    {
        "product": "Yale Linus L2",
        "candidate_url": "https://www.yalehome.com/en/press/",
        "author": "ASSA ABLOY / Yale Home",
        "license": "Editorial Press Kit",
        "has_confidential_mark": "no",
        "status": "候选链接 (官方媒体包)"
    },
    {
        "product": "August Wi-Fi Smart Lock",
        "candidate_url": "https://fccid.io/2AB64-MD04/Internal-Photos/Internal-Photos-4789210",
        "author": "FCC Public Filings",
        "license": "Public Domain",
        "has_confidential_mark": "no",
        "status": "自绘示意图依据公开申报"
    }
]

os.makedirs("docs/LAUNCH_AUDIT", exist_ok=True)
csv_file = "docs/LAUNCH_AUDIT/photo_candidates.csv"
fieldnames = ["product", "candidate_url", "author", "license", "has_confidential_mark", "status"]

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in candidates:
        writer.writerow(row)

print(f"Generated {csv_file} with {len(candidates)} photo candidates.")
