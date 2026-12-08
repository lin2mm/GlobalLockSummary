import csv
import os

# Define the models catalog based on pages and competitors.json
models = [
    {
        "brand": "Nuki",
        "model": "Smart Lock 3.0 / 3.0 Pro",
        "generation": "Gen 3",
        "product_page_url_zh": "/zh/competitors-nuki-3",
        "product_page_url_en": "/en/competitors-nuki-3",
        "release_year": "2021",
        "official_source_url": "https://nuki.io",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.2",
        "torque_basis": "二手参考",
        "torque_source_url": "https://tedee.com/smart-locks-compared/",
        "note": "外装夹钥匙方案"
    },
    {
        "brand": "Nuki",
        "model": "Smart Lock 4.0 Pro",
        "generation": "Gen 4",
        "product_page_url_zh": "/zh/competitors-nuki-4-pro",
        "product_page_url_en": "/en/competitors-nuki-4-pro",
        "release_year": "2023",
        "official_source_url": "https://nuki.io",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.2",
        "torque_basis": "工程假设",
        "torque_source_url": "未获取",
        "note": "内置 Matter over Thread"
    },
    {
        "brand": "Nuki",
        "model": "Smart Lock Ultra",
        "generation": "Gen 5",
        "product_page_url_zh": "/zh/competitors-nuki-smart-lock-ultra",
        "product_page_url_en": "/en/competitors-nuki-smart-lock-ultra",
        "release_year": "2024",
        "official_source_url": "https://nuki.io",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "依据公开申报重绘",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "2.0",
        "torque_basis": "官方标称",
        "torque_source_url": "https://nuki.io/en/smart-lock-ultra/",
        "note": "无刷无齿槽电机超短轴"
    },
    {
        "brand": "Tedee",
        "model": "Tedee PRO",
        "generation": "Gen 2",
        "product_page_url_zh": "/zh/competitors-tedee-pro",
        "product_page_url_en": "/en/competitors-tedee-pro",
        "release_year": "2021",
        "official_source_url": "https://tedee.com/product/tedee-black-smart-lock/",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "2.0",
        "torque_basis": "官方标称",
        "torque_source_url": "https://tedee.com/product/tedee-black-smart-lock/",
        "note": "全金属铝合金紧凑型"
    },
    {
        "brand": "Tedee",
        "model": "Tedee GO",
        "generation": "Gen 3",
        "product_page_url_zh": "/zh/competitors-tedee-go",
        "product_page_url_en": "/en/competitors-tedee-go",
        "release_year": "2023",
        "official_source_url": "https://tedee.com",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.6",
        "torque_basis": "官方标称",
        "torque_source_url": "https://tedee.com",
        "note": "3节CR123A供电塑料外壳"
    },
    {
        "brand": "Tedee",
        "model": "Tedee GO2",
        "generation": "Gen 4",
        "product_page_url_zh": "/zh/competitors-tedee-go2",
        "product_page_url_en": "/en/competitors-tedee-go2",
        "release_year": "2024",
        "official_source_url": "https://tedee.com/product/tedee-go2-cylinder-bundle/",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.6",
        "torque_basis": "官方标称",
        "torque_source_url": "https://tedee.com/product/tedee-go2-cylinder-bundle/",
        "note": "模组化锁芯配套"
    },
    {
        "brand": "LOQED",
        "model": "Touch Smart Lock",
        "generation": "Gen 1",
        "product_page_url_zh": "/zh/competitors-loqed-touch",
        "product_page_url_en": "/en/competitors-loqed-touch",
        "release_year": "2021",
        "official_source_url": "https://www.shelly.com/pages/shelly-loqed-smart-locks",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "2.2",
        "torque_basis": "二手参考",
        "torque_source_url": "未获取",
        "note": "专为欧标多点锁打造无钥匙设计"
    },
    {
        "brand": "SwitchBot",
        "model": "Lock Pro",
        "generation": "Gen 2",
        "product_page_url_zh": "/zh/competitors-switchbot-lock-pro",
        "product_page_url_en": "/en/competitors-switchbot-lock-pro",
        "release_year": "2023",
        "official_source_url": "https://www.switch-bot.com",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "依据公开申报重绘",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.5",
        "torque_basis": "工程假设",
        "torque_source_url": "未获取",
        "note": "自适应夹头方案"
    },
    {
        "brand": "Danalock",
        "model": "Danalock V3",
        "generation": "Gen 3",
        "product_page_url_zh": "/zh/competitors-danalock-v3",
        "product_page_url_en": "/en/competitors-danalock-v3",
        "release_year": "2017",
        "official_source_url": "https://danalock.com",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.5",
        "torque_basis": "二手参考",
        "torque_source_url": "https://tedee.com/smart-locks-compared/",
        "note": "扭矩 1.5 Nm 见第三方博文实测"
    },
    {
        "brand": "Yale",
        "model": "Linus L2",
        "generation": "Gen 2",
        "product_page_url_zh": "/zh/competitors-yale-linus-l2",
        "product_page_url_en": "/en/competitors-yale-linus-l2",
        "release_year": "2024",
        "official_source_url": "https://www.yalehome.com",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.5",
        "torque_basis": "二手参考",
        "torque_source_url": "https://tedee.com/smart-locks-compared/",
        "note": "Yale 欧式长条外形方案"
    },
    {
        "brand": "August",
        "model": "Wi-Fi Smart Lock",
        "generation": "Gen 4",
        "product_page_url_zh": "/zh/competitors-august-wifi",
        "product_page_url_en": "/en/competitors-august-wifi",
        "release_year": "2020",
        "official_source_url": "https://august.com",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "自测自绘矢量归档",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.4",
        "torque_basis": "工程假设",
        "torque_source_url": "未获取",
        "note": "北美美标插销锁改装标杆"
    },
    {
        "brand": "Level",
        "model": "Level Bolt",
        "generation": "Gen 1",
        "product_page_url_zh": "/zh/competitors-level-bolt",
        "product_page_url_en": "/en/competitors-level-bolt",
        "release_year": "2020",
        "official_source_url": "https://level.co",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "依据公开申报重绘",
        "photo_license": "CC BY 4.0",
        "nominal_torque_nm": "1.2",
        "torque_basis": "工程假设",
        "torque_source_url": "未获取",
        "note": "隐藏式锁芯传动方案"
    }
]

os.makedirs("docs/LAUNCH_AUDIT", exist_ok=True)
csv_file = "docs/LAUNCH_AUDIT/competitor_master.csv"
fieldnames = [
    "brand", "model", "generation", "product_page_url_zh", "product_page_url_en",
    "release_year", "official_source_url", "has_photo", "photo_kind",
    "photo_source_url", "photo_license", "nominal_torque_nm", "torque_basis",
    "torque_source_url", "note"
]

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in models:
        writer.writerow(row)

print(f"Generated {csv_file} with {len(models)} models across {len(set(m['brand'] for m in models))} brands.")
