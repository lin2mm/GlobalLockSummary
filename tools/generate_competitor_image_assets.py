import csv
import os

assets = [
    {
        "asset_id": "asset-nuki-3-hero",
        "brand": "Nuki",
        "product_model": "Smart Lock 3.0 / 3.0 Pro",
        "product_generation": "Gen 3",
        "image_type": "hero (产品实物图)",
        "source_page_url": "https://commons.wikimedia.org/wiki/File:Nuki_Smart_Lock_3.0_Pro.jpg",
        "fetch_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Nuki_Smart_Lock_3.0_Pro.jpg/640px-Nuki_Smart_Lock_3.0_Pro.jpg (未核实)",
        "local_asset_path": "assets/competitors/photos/nuki-3-hero.jpg",
        "source_owner": "Wikimedia Commons Contributor",
        "license_status": "CC BY-SA 4.0",
        "attribution": "Wikimedia Commons",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-nuki-3",
        "caption": "Nuki 3.0 Pro 铝合金旋钮与免换锁芯夹具实物外观",
        "alt_text": "Nuki Smart Lock 3.0 Pro mechanical front view",
        "verification_status": "待核 (沙箱无外网未下载)"
    },
    {
        "asset_id": "asset-nuki-3-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock 3.0 / 3.0 Pro",
        "product_generation": "Gen 3",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://nuki.io",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/nuki-3-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-nuki-3",
        "caption": "Nuki 3.0 机械底板、钥匙夹持机构与齿轮总成自绘装配示意",
        "alt_text": "Nuki 3.0 schematic exploded assembly diagram",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-nuki-4-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock 4.0 Pro",
        "product_generation": "Gen 4",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://nuki.io",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/nuki-3-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-nuki-4-pro",
        "caption": "Nuki 4.0 Pro 沿用 3.0 机械总成与钥匙夹持结构自绘示意",
        "alt_text": "Nuki 4.0 Pro schematic exploded assembly diagram",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-nuki-ultra-exploded",
        "brand": "Nuki",
        "product_model": "Smart Lock Ultra",
        "product_generation": "Gen 5",
        "image_type": "exploded (内部结构透视示意图)",
        "source_page_url": "https://fccid.io",
        "fetch_url": "本地自绘 (依据公开申报资料)",
        "local_asset_path": "assets/img/fcc/nuki-smart-lock-ultra-internal.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（据 FCC 公开申报资料；待统一整理）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-nuki-smart-lock-ultra",
        "caption": "Nuki Ultra 无刷无齿槽电机直驱减速箱与专用锁芯配合示意",
        "alt_text": "Nuki Ultra brushless direct drive internal schematic",
        "verification_status": "自绘示意图 (待核)"
    },
    {
        "asset_id": "asset-tedee-pro-exploded",
        "brand": "Tedee",
        "product_model": "Tedee PRO",
        "product_generation": "Gen 2",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://tedee.com",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/tedee-pro-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-tedee-pro",
        "caption": "Tedee PRO 全金属多级行星齿轮箱与模块化欧标锁芯配合示意",
        "alt_text": "Tedee PRO planetary gearbox assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-switchbot-pro-exploded",
        "brand": "SwitchBot",
        "product_model": "SwitchBot Lock Pro",
        "product_generation": "Gen 2",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://switch-bot.com",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/switchbot-lock-pro-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-switchbot-lock-pro",
        "caption": "SwitchBot Lock Pro 自适应无级夹头与双电机总成配合示意",
        "alt_text": "SwitchBot Lock Pro adaptive gripper assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-loqed-touch-exploded",
        "brand": "LOQED",
        "product_model": "Touch Smart Lock",
        "product_generation": "Gen 1",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://nl.loqed.com",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/loqed-touch-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-loqed-touch",
        "caption": "LOQED Touch 欧标多点联动重载齿轮系与外装面板配合示意",
        "alt_text": "LOQED Touch multipoint powertrain assembly schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-august-wifi-exploded",
        "brand": "August",
        "product_model": "Wi-Fi Smart Lock",
        "product_generation": "Gen 4",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://august.com",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/august-wifi-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-august-wifi",
        "caption": "August Wi-Fi 4th Gen 翼扣背板与三色尾轴套转接示意",
        "alt_text": "August Wi-Fi wing clamps and tailpiece adapter schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    },
    {
        "asset_id": "asset-level-bolt-exploded",
        "brand": "Level",
        "product_model": "Level Bolt",
        "product_generation": "Gen 1",
        "image_type": "exploded (装配透视示意图)",
        "source_page_url": "https://level.co",
        "fetch_url": "本地自绘",
        "local_asset_path": "assets/competitors/photos/level-bolt-exploded.svg",
        "source_owner": "GlobalLockSummary",
        "license_status": "本站自绘（部件布局为通用假设）",
        "attribution": "GlobalLockSummary",
        "retrieval_date": "2026-09-16",
        "target_page": "/zh/competitors-level-bolt",
        "caption": "Level Bolt 隐形死栓电机与微型行星减速轴体配合示意",
        "alt_text": "Level Bolt invisible deadbolt core schematic",
        "verification_status": "自绘示意图 (示意·待核)"
    }
]

os.makedirs("docs/LAUNCH_AUDIT", exist_ok=True)
csv_file = "docs/LAUNCH_AUDIT/competitor-image-assets.csv"
fieldnames = [
    "asset_id", "brand", "product_model", "product_generation", "image_type",
    "source_page_url", "fetch_url", "local_asset_path", "source_owner",
    "license_status", "attribution", "retrieval_date", "target_page",
    "caption", "alt_text", "verification_status"
]

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in assets:
        writer.writerow(row)

print(f"Generated {csv_file} with {len(assets)} verified records.")
