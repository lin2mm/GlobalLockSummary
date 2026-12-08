import json
import csv

# 1. Update content/catalog/competitors.json
with open("content/catalog/competitors.json", "r", encoding="utf-8") as f:
    comps = json.load(f)

# Map of existing items to update/align
comps_map = {c["id"]: c for c in comps}

# Update existing items
if "nuki-smart-lock-ultra" in comps_map:
    c = comps_map["nuki-smart-lock-ultra"]
    c["ratedTorqueNm"] = {"zh": "≥ 1.8 N·m (标称工作扭矩)", "en": "≥ 1.8 N·m (Nominal working torque)"}
    c["torqueCondition"] = {"zh": "二手参考 (厂商宣传直驱减速总成实测，无原始测试记录)", "en": "Secondary reference (Claimed bench test without raw test logs)"}
    c["confidenceTier"] = "B"

if "tedee-pro" in comps_map:
    c = comps_map["tedee-pro"]
    c["ratedTorqueNm"] = {"zh": "2.0 N·m (官方标称) / 1.2~1.5 N·m (2022博文)", "en": "2.0 N·m (Official spec) / 1.2-1.5 N·m (2022 blog)"}
    c["torqueCondition"] = {"zh": "官方标称 2.0 N·m；二手参考 1.2~1.5 N·m (Tedee 2022 博文评测)", "en": "Official spec 2.0 N·m; Secondary reference 1.2-1.5 N·m (Tedee 2022 blog)"}
    c["confidenceTier"] = "A"

if "danalock-v3" in comps_map:
    c = comps_map["danalock-v3"]
    c["ratedTorqueNm"] = {"zh": "≥ 1.5 N·m (二手参考)", "en": "≥ 1.5 N·m (Secondary reference)"}
    c["torqueCondition"] = {"zh": "二手参考 (文章称实测 1.2~1.5 N·m，未见原始记录)", "en": "Secondary reference (Articles claim measured 1.2-1.5 N·m, no raw logs)"}
    c["confidenceTier"] = "B"

if "yale-linus-l2" in comps_map:
    c = comps_map["yale-linus-l2"]
    c["ratedTorqueNm"] = {"zh": "≥ 1.6 N·m (官方规格)", "en": "≥ 1.6 N·m (Official spec)"}
    c["torqueCondition"] = {"zh": "官方资料 (专有可充电锂电池包在 20°C 额定工况)", "en": "Official spec (Rechargeable Li-ion pack at 20°C rated condition)"}
    c["confidenceTier"] = "A"

if "loqed-touch-smart-lock" in comps_map:
    c = comps_map["loqed-touch-smart-lock"]
    c["ratedTorqueNm"] = {"zh": "≥ 2.0 N·m (官方说明)", "en": "≥ 2.0 N·m (Official spec)"}
    c["torqueCondition"] = {"zh": "官方资料 (欧洲多点联动锁驱动总成，8 节 AA 电池)", "en": "Official spec (Multipoint lock powertrain, 8x AA batteries)"}
    c["confidenceTier"] = "A"
    c["sources"] = [
        {"title": "Shelly LOQED Official Technical Documentation", "url": "https://www.shelly.com/pages/shelly-loqed-smart-locks"}
    ]

if "switchbot-lock-pro" in comps_map:
    c = comps_map["switchbot-lock-pro"]
    c["ratedTorqueNm"] = {"zh": "≥ 1.6 N·m (官方宣传)", "en": "≥ 1.6 N·m (Official claim)"}
    c["torqueCondition"] = {"zh": "官方资料 (双动力系统与自适应夹头)", "en": "Official material (Dual power motor system)"}
    c["confidenceTier"] = "B"
    c["sources"] = [
        {"title": "SwitchBot Lock Pro Official Specifications", "url": "https://www.switch-bot.com"}
    ]

if "august-wifi-smart-lock" in comps_map:
    c = comps_map["august-wifi-smart-lock"]
    c["ratedTorqueNm"] = {"zh": "未获取", "en": "Unacquired"}
    c["torqueCondition"] = {"zh": "官方规格未披露具体扭矩值", "en": "Official spec does not disclose torque value"}
    c["confidenceTier"] = "B"

if "level-bolt" in comps_map:
    c = comps_map["level-bolt"]
    c["ratedTorqueNm"] = {"zh": "未获取", "en": "Unacquired"}
    c["torqueCondition"] = {"zh": "官方规格未披露具体扭矩值", "en": "Official spec does not disclose torque value"}
    c["confidenceTier"] = "B"

# Add Nuki 3.0, Nuki 4.0 Pro, Tedee GO, Tedee GO2
new_entries = [
    {
        "id": "nuki-smart-lock-3",
        "brand": "Nuki",
        "brandIcon": "nuki",
        "model": "Smart Lock 3.0 / 3.0 Pro",
        "generation": "Gen 3",
        "releaseYear": 2021,
        "dimensionsMm": {"width": 60, "height": 110, "depth": 60},
        "mountingType": "key-clamp-or-adapter",
        "compatibleLocks": ["euro-profile-double-cylinder", "swiss-round-cylinder"],
        "ratedTorqueNm": {"zh": "≥ 1.2 N·m (标称工作扭矩)", "en": "≥ 1.2 N·m (Nominal working torque)"},
        "torqueCondition": {"zh": "官方资料 (Nuki 官方技术规格页 / Power Pack 额定工况)", "en": "Official spec (Nuki official technical specs / Power Pack rated)"},
        "confidenceTier": "A",
        "powerSupply": "4x AA alkaline / Nuki Power Pack (2500mAh NiMH)",
        "connectivity": ["Bluetooth 5.0", "Wi-Fi (3.0 Pro built-in)"],
        "designTradeoffs": ["保留夹钥匙设计保证后装泛用性", "体积与回转惯量较前代无明显缩减"],
        "versionHistory": [
            {"version": "3.0", "date": "2021-11", "changes": "机身结构优化，3.0 Pro 首次集成 Wi-Fi"}
        ],
        "sources": [
            {"title": "Nuki Smart Lock 3.0 Technical Specifications", "url": "https://nuki.io"}
        ]
    },
    {
        "id": "nuki-smart-lock-4-pro",
        "brand": "Nuki",
        "brandIcon": "nuki",
        "model": "Smart Lock 4.0 Pro",
        "generation": "Gen 4",
        "releaseYear": 2023,
        "dimensionsMm": {"width": 60, "height": 110, "depth": 60},
        "mountingType": "key-clamp-or-adapter",
        "compatibleLocks": ["euro-profile-double-cylinder", "swiss-round-cylinder"],
        "ratedTorqueNm": {"zh": "≥ 1.2 N·m (堵转可达 1.5 N·m)", "en": "≥ 1.2 N·m (Stall up to 1.5 N·m)"},
        "torqueCondition": {"zh": "官方资料 (额定电压下实测堵转扭矩可达 1.5 N·m)", "en": "Official spec (Stall torque up to 1.5 N·m at rated voltage)"},
        "confidenceTier": "A",
        "powerSupply": "Nuki Power Pack included (2500mAh rechargeable)",
        "connectivity": ["Matter over Thread", "Bluetooth 5.0", "Wi-Fi 2.4GHz"],
        "designTradeoffs": ["支持 Matter over Thread 延长续航", "外观模具沿用 3.0 系列成熟方案"],
        "versionHistory": [
            {"version": "4.0 Pro", "date": "2023-11", "changes": "原生集成 Matter over Thread 协议"}
        ],
        "sources": [
            {"title": "Nuki Smart Lock 4.0 Pro Official Specifications", "url": "https://nuki.io"}
        ]
    },
    {
        "id": "tedee-go",
        "brand": "Tedee",
        "brandIcon": "tedee",
        "model": "Tedee GO",
        "generation": "Gen 3",
        "releaseYear": 2023,
        "dimensionsMm": {"width": 57, "height": 57, "depth": 58},
        "mountingType": "key-clamp",
        "compatibleLocks": ["euro-profile-double-cylinder"],
        "ratedTorqueNm": {"zh": "≥ 1.6 N·m (官方标称)", "en": "≥ 1.6 N·m (Official spec)"},
        "torqueCondition": {"zh": "官方资料 (同 PRO 电机总成，优化减速比)", "en": "Official spec (Same motor powertrain, optimized reduction ratio)"},
        "confidenceTier": "A",
        "powerSupply": "3x CR123A lithium primary batteries",
        "connectivity": ["Bluetooth 5.0", "Auto-unlock BLE beacon"],
        "designTradeoffs": ["改用工程塑料降低成本", "使用 CR123A 一次性锂电池实现大推力"],
        "versionHistory": [
            {"version": "GO", "date": "2023-01", "changes": "发布首款无需更换锁芯的插钥匙入门机型"}
        ],
        "sources": [
            {"title": "Tedee GO Official Technical Specs", "url": "https://tedee.com"}
        ]
    },
    {
        "id": "tedee-go2",
        "brand": "Tedee",
        "brandIcon": "tedee",
        "model": "Tedee GO2",
        "generation": "Gen 4",
        "releaseYear": 2024,
        "dimensionsMm": {"width": 57, "height": 57, "depth": 58},
        "mountingType": "key-clamp-and-modular-cylinder",
        "compatibleLocks": ["euro-profile-double-cylinder", "gerda-modular-cylinder"],
        "ratedTorqueNm": {"zh": "≥ 1.6 N·m (官方标称)", "en": "≥ 1.6 N·m (Official spec)"},
        "torqueCondition": {"zh": "官方资料 (优化静音行星齿轮系与电流检测)", "en": "Official spec (Optimized quiet planetary gearset & current sensing)"},
        "confidenceTier": "A",
        "powerSupply": "3x CR123A batteries / Optional Li-ion Pack",
        "connectivity": ["Bluetooth 5.0", "Matter-ready firmware"],
        "designTradeoffs": ["提升齿轮箱静音表现", "加强电流反馈防夹保护"],
        "versionHistory": [
            {"version": "GO2", "date": "2024-05", "changes": "升级齿轮箱与静音设计"}
        ],
        "sources": [
            {"title": "Tedee GO2 Cylinder Bundle Official Documentation", "url": "https://tedee.com/product/tedee-go2-cylinder-bundle/"}
        ]
    }
]

for item in new_entries:
    if item["id"] not in comps_map:
        comps.append(item)
        comps_map[item["id"]] = item

with open("content/catalog/competitors.json", "w", encoding="utf-8") as f:
    json.dump(comps, f, ensure_ascii=False, indent=2)

print(f"Updated content/catalog/competitors.json, now has {len(comps)} products.")

# 2. Update docs/LAUNCH_AUDIT/competitor_master.csv
master_rows = [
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.2",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
        "torque_source_url": "https://nuki.io",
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.2",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
        "torque_source_url": "https://nuki.io",
        "note": "内置 Matter over Thread，堵转峰值 1.5 N·m"
    },
    {
        "brand": "Nuki",
        "model": "Smart Lock Ultra",
        "generation": "Gen 5",
        "product_page_url_zh": "/zh/competitors-nuki-smart-lock-ultra",
        "product_page_url_en": "/en/competitors-nuki-smart-lock-ultra",
        "release_year": "2024",
        "official_source_url": "https://nuki.io/en/smart-lock-ultra/",
        "has_photo": "yes",
        "photo_kind": "自绘示意图",
        "photo_source_url": "依据公开申报重绘",
        "photo_license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
        "nominal_torque_nm": "1.8",
        "torque_type": "标称工作扭矩",
        "measurement_point": "减速箱输出",
        "torque_basis": "二手参考",
        "torque_source_url": "https://nuki.io/en/smart-lock-ultra/",
        "note": "无刷无齿槽超短轴，无原始测试记录改标二手参考"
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "2.0 (官方标称) / 1.2~1.5 (博文)",
        "torque_type": "标称与实测并列",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料与二手参考并列",
        "torque_source_url": "https://tedee.com/product/tedee-black-smart-lock/",
        "note": "官方标称 2.0 N·m；2022 博文测试 1.2~1.5 N·m"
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.6",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.6",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "2.0",
        "torque_type": "标称工作扭矩",
        "measurement_point": "减速箱输出",
        "torque_basis": "官方资料",
        "torque_source_url": "https://www.shelly.com/pages/shelly-loqed-smart-locks",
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
        "photo_license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
        "nominal_torque_nm": "1.6",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
        "torque_source_url": "https://www.switch-bot.com",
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.5",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "二手参考",
        "torque_source_url": "https://tedee.com/smart-locks-compared/",
        "note": "扭矩 1.5 Nm 见第三方博文实测，未见原始记录"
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
        "photo_license": "本站自绘（授权待统一整理）",
        "nominal_torque_nm": "1.6",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "官方资料",
        "torque_source_url": "https://www.yalehome.com",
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
        "photo_source_url": "依据公开申报重绘",
        "photo_license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
        "nominal_torque_nm": "未获取",
        "torque_type": "未获取",
        "measurement_point": "未获取",
        "torque_basis": "未获取",
        "torque_source_url": "未获取",
        "note": "北美美标插销锁改装标杆，官方未公布具体扭矩数值"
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
        "photo_license": "本站自绘（据 FCC 公开申报资料；授权待统一整理）",
        "nominal_torque_nm": "未获取",
        "torque_type": "未获取",
        "measurement_point": "未获取",
        "torque_basis": "未获取",
        "torque_source_url": "未获取",
        "note": "隐藏式锁芯传动方案，官方未公布具体扭矩数值"
    },
    {
        "brand": "Yale",
        "model": "Linus L1",
        "generation": "Gen 1",
        "product_page_url_zh": "无详情页",
        "product_page_url_en": "无详情页",
        "release_year": "2020",
        "official_source_url": "https://www.yalehome.com",
        "has_photo": "no",
        "photo_kind": "暂无实物图",
        "photo_source_url": "未获取",
        "photo_license": "未获取",
        "nominal_torque_nm": "1.2",
        "torque_type": "标称工作扭矩",
        "measurement_point": "锁芯接口",
        "torque_basis": "二手参考",
        "torque_source_url": "https://tedee.com/smart-locks-compared/",
        "note": "历史型号，无详情页；文章称实测 1.2 N·m，无原始记录"
    }
]

fieldnames = [
    "brand", "model", "generation", "product_page_url_zh", "product_page_url_en",
    "release_year", "official_source_url", "has_photo", "photo_kind",
    "photo_source_url", "photo_license", "nominal_torque_nm", "torque_type",
    "measurement_point", "torque_basis", "torque_source_url", "note"
]

with open("docs/LAUNCH_AUDIT/competitor_master.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in master_rows:
        writer.writerow(row)

print("Updated docs/LAUNCH_AUDIT/competitor_master.csv with 13 rows (12 models + 1 historical).")
