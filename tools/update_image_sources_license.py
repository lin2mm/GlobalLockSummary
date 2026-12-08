import json

sources = [
  {
    "file": "/assets/img/fcc/nuki-smart-lock-ultra-internal.svg",
    "product": "Nuki Smart Lock Ultra",
    "slot": "exploded",
    "source_url": "https://fccid.io/2BH6T012518(来源:fccid.io公开页面,未联网复核,待核)",
    "author": "GlobalLockSummary (本站工程示意图(非申报原件) 2BH6T012518(来源:fccid.io公开页面,未联网复核,待核))",
    "license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
    "retrieved_date": "2026-09-16",
    "kind": "自绘示意图"
  },
  {
    "file": "/assets/img/fcc/switchbot-lock-pro-internal.svg",
    "product": "SwitchBot Lock Pro",
    "slot": "exploded",
    "source_url": "https://fccid.io/2AKXB-W3500000",
    "author": "GlobalLockSummary (本站工程示意图(非申报原件) 2AKXB-W3500000)",
    "license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
    "retrieved_date": "2026-09-16",
    "kind": "自绘示意图"
  },
  {
    "file": "/assets/img/fcc/level-bolt-internal.svg",
    "product": "Level Bolt",
    "slot": "exploded",
    "source_url": "https://fccid.io/未获取",
    "author": "GlobalLockSummary (本站工程示意图(非申报原件) 未获取)",
    "license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
    "retrieved_date": "2026-09-16",
    "kind": "自绘示意图"
  },
  {
    "file": "/assets/img/competitors/own/tedee-pro-annotated.svg",
    "product": "Tedee PRO",
    "slot": "exploded",
    "source_url": "https://tedee.com/product/tedee-black-smart-lock/",
    "author": "GlobalLockSummary (依据 Tedee 官方公开技术规格)",
    "license": "本站自绘（据官方公开规格重绘；授权待统一整理）",
    "retrieved_date": "2026-09-16",
    "kind": "自绘示意图"
  }
]

with open("content/catalog/image_sources.json", "w", encoding="utf-8") as f:
    json.dump(sources, f, ensure_ascii=False, indent=2)

print("Updated content/catalog/image_sources.json with accurate license notes.")
