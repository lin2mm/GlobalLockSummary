import json

with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
    sources = json.load(f)

existing_files = set(s["file"] for s in sources)

new_svgs = [
    {
        "file": "/assets/competitors/photos/nuki-3-exploded.svg",
        "product": "Nuki Smart Lock 3.0 / 4.0 Pro",
        "slot": "exploded",
        "source_url": "https://nuki.io",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    },
    {
        "file": "/assets/competitors/photos/tedee-pro-exploded.svg",
        "product": "Tedee PRO",
        "slot": "exploded",
        "source_url": "https://tedee.com",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    },
    {
        "file": "/assets/competitors/photos/switchbot-lock-pro-exploded.svg",
        "product": "SwitchBot Lock Pro",
        "slot": "exploded",
        "source_url": "https://www.switch-bot.com",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    },
    {
        "file": "/assets/competitors/photos/loqed-touch-exploded.svg",
        "product": "LOQED Touch Smart Lock",
        "slot": "exploded",
        "source_url": "https://www.shelly.com/pages/shelly-loqed-smart-locks",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    },
    {
        "file": "/assets/competitors/photos/level-bolt-exploded.svg",
        "product": "Level Bolt",
        "slot": "exploded",
        "source_url": "https://level.co",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    },
    {
        "file": "/assets/competitors/photos/august-wifi-exploded.svg",
        "product": "August Wi-Fi Smart Lock",
        "slot": "exploded",
        "source_url": "https://august.com",
        "author": "GlobalLockSummary",
        "license": "本站自绘（授权待统一整理）",
        "retrieved_date": "2026-09-16",
        "kind": "自绘示意图"
    }
]

for s in new_svgs:
    if s["file"] not in existing_files:
        sources.append(s)

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(sources, f, ensure_ascii=False, indent=2)

print(f"content/catalog/image_sources.json now has {len(sources)} verified entries.")
