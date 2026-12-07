import json

# Read current timeline.json
with open('content/catalog/timeline.json', 'r', encoding='utf-8') as f:
    brands = json.load(f)

# Update or add missing generations: Nuki Go, Nuki Pro 5th Gen (pending/unannounced), Tedee GO2 (2025-03), etc.
# Also add European candidates: SwitchBot Lock, SwitchBot Lock Pro, Loqed Touch, Sesame Candy House
# Also add US Deadbolt section: August, Level, Wyze

# Check existing brands
brand_map = {b['brand']: b for b in brands}

# 1. Enrich Nuki generations
nuki_gens = brand_map['Nuki']['generations']
# Ensure Nuki 1.0, 2.0, 3.0, 3.0 Pro, 4th, 4.0 Pro, Ultra, Go, Pro (Gen 5)
nuki_ids = [g['id'] for g in nuki_gens]
if 'nuki-go' not in nuki_ids:
    nuki_gens.append({
        "id": "nuki-go",
        "name": "Nuki Smart Lock Go / Entry",
        "release": "待核 (未获取公开上市记录)",
        "releaseSource": {
            "zh": "官方产品线规划检索无对应独立硬件条目 (待核)",
            "en": "No independent hardware release found in official product lines (Pending verification)"
        },
        "mountingType": {
            "zh": "未获取 (暂无官方硬件发布)",
            "en": "Not available (no official hardware launch)"
        },
        "dimensionsMm": {
            "zh": "未获取",
            "en": "Not available"
        },
        "dimensionSource": "Pending official release",
        "torque": "未获取",
        "torqueCondition": {
            "zh": "未获取",
            "en": "Not available"
        },
        "power": {
            "zh": "未获取",
            "en": "Not available"
        },
        "connectivity": {
            "zh": "未获取",
            "en": "Not available"
        },
        "keyChanges": {
            "zh": "业内传闻入门级型号，截至当前官方未发布正式产品",
            "en": "Industry rumor of entry-level SKU; no official hardware released to date"
        }
    })

# 2. Add SwitchBot (Euro & US)
switchbot_brand = {
    "brand": "SwitchBot",
    "brandIcon": "/assets/img/brands/switchbot.svg",
    "region": "Global / Europe & US",
    "generations": [
        {
            "id": "switchbot-lock",
            "name": "SwitchBot Lock (初代外挂锁)",
            "release": "2022-01",
            "releaseSource": {
                "zh": "SwitchBot Official Press Release & CES 2022 (Jan 2022) [FCC ID: 2AKXB-W1601700]",
                "en": "SwitchBot Official Press Release & CES 2022 (Jan 2022) [FCC ID: 2AKXB-W1601700]"
            },
            "mountingType": {
                "zh": "保留原锁芯 (3M VHB 背胶贴装，多种旋钮配件夹持)",
                "en": "Key-turn / thumbturn retrofit via 3M VHB adhesive and multi-adapter clamp"
            },
            "dimensionsMm": {
                "zh": "111.6 × 59 × 73.2 mm (ABS 工程塑料机身)",
                "en": "111.6 × 59 × 73.2 mm (ABS engineering plastic chassis)"
            },
            "dimensionSource": "SwitchBot Official Specification Sheet",
            "torque": "≥ 1.0 N·m (标称峰值)",
            "torqueCondition": {
                "zh": "2 节 3V CR123A 电池额定工况",
                "en": "2x 3V CR123A battery rated condition"
            },
            "power": {
                "zh": "2 节 CR123A 锂电池 (标称续航 6 个月)",
                "en": "2x CR123A lithium batteries (nominal 6 months)"
            },
            "connectivity": {
                "zh": "BLE 5.0 (支持 SwitchBot Hub 桥接)",
                "en": "BLE 5.0 (supports SwitchBot Hub bridge)"
            },
            "keyChanges": {
                "zh": "多卡爪自适应底座，支持欧标钥匙与美标旋钮，高度依赖双面背胶固定",
                "en": "Multi-adapter cradle supporting Euro keys and US turnknobs, heavily reliant on adhesive mounting"
            }
        },
        {
            "id": "switchbot-lock-pro",
            "name": "SwitchBot Lock Pro (铝合金微调款)",
            "release": "2024-03",
            "releaseSource": {
                "zh": "SwitchBot Official Product Launch & IFA 2024 (Mar 2024)",
                "en": "SwitchBot Official Product Launch & IFA 2024 (Mar 2024)"
            },
            "mountingType": {
                "zh": "保留原锁芯 (铝合金双夹片螺栓锁紧 / 背胶固定)",
                "en": "Key-turn retrofit with dual aluminum clamp screws or adhesive"
            },
            "dimensionsMm": {
                "zh": "120 × 59 × 83.9 mm (铝镁合金机身 + 实体按键)",
                "en": "120 × 59 × 83.9 mm (aluminum-magnesium alloy body + physical button)"
            },
            "dimensionSource": "SwitchBot Lock Pro User Manual",
            "torque": "≥ 1.6 N·m (提升高阻力锁体驱动能力)",
            "torqueCondition": {
                "zh": "4 节 AA 电池或专属双回路双电芯锂电池包",
                "en": "4x AA batteries or optional Dual Power Pack"
            },
            "power": {
                "zh": "4 节 AA 电池 (或专属 USB-C 双锂电池包)",
                "en": "4x AA batteries (or optional USB-C Dual Power Pack)"
            },
            "connectivity": {
                "zh": "Matter over Thread (需配 Hub 2), BLE 5.0",
                "en": "Matter over Thread (via Hub 2), BLE 5.0"
            },
            "keyChanges": {
                "zh": "金属快装底板，支持一键快开 Quick Key，动力提升并支持双电池包不间断供电",
                "en": "Metal quick-mount bracket, Quick Key single click unlock, dual power battery backup"
            }
        }
    ]
}

# 3. Add Loqed Touch (Euro Cylinder replacement)
loqed_brand = {
    "brand": "LOQED",
    "brandIcon": "/assets/img/brands/loqed.svg",
    "region": "Europe (Netherlands)",
    "generations": [
        {
            "id": "loqed-touch-smart-lock",
            "name": "LOQED Touch Smart Lock",
            "release": "2021-02",
            "releaseSource": {
                "zh": "LOQED Official Launch & SKG*** Certification Record (Feb 2021)",
                "en": "LOQED Official Launch & SKG*** Certification Record (Feb 2021)"
            },
            "mountingType": {
                "zh": "更换专用欧标锁芯与整套内外装面板总成 (SKG*** 认证)",
                "en": "Replaces Euro cylinder and full inner/outer escutcheon assembly (SKG*** certified)"
            },
            "dimensionsMm": {
                "zh": "内机: 284 × 60 × 29 mm; 外触控板: 51 × 51 × 11 mm",
                "en": "Indoor: 284 × 60 × 29 mm; Outdoor: 51 × 51 × 11 mm"
            },
            "dimensionSource": "LOQED Touch Installation Guide & SKG Certificate",
            "torque": "≥ 2.0 N·m (专为驱动欧洲重型三点/五点多点联动锁体设计)",
            "torqueCondition": {
                "zh": "8 节 AA 碱性电池满载额定驱动",
                "en": "8x AA alkaline fresh cells under multipoint load"
            },
            "power": {
                "zh": "8 节 AA 电池 (标称续航 9-12 个月)",
                "en": "8x AA batteries (nominal 9-12 months)"
            },
            "connectivity": {
                "zh": "内置 Wi-Fi 2.4GHz, BLE 5.0",
                "en": "Built-in Wi-Fi 2.4GHz, BLE 5.0"
            },
            "keyChanges": {
                "zh": "彻底无钥匙设计 (100% Keyless)，通过 SKG 3星最高防盗认证，支持电容触控与防拖拽离合",
                "en": "100% keyless design, SKG 3-star high security certification, capacitive touch entry"
            }
        }
    ]
}

# 4. Add US Deadbolt Retrofit Section (August, Level, Wyze)
us_brands = [
    {
        "brand": "August Home (US Deadbolt)",
        "brandIcon": "/assets/img/brands/august.svg",
        "region": "North America (ANSI/BHMA Deadbolts)",
        "note": "锁体标准与欧洲不同：专用于北美标准 54mm 孔单向呆锁尾轴，不兼容欧标 17×33mm 锁芯",
        "noteEn": "Lock standard differs from Europe: dedicated to North American 54mm deadbolt tailpieces, incompatible with Euro cylinders",
        "generations": [
            {
                "id": "august-smart-lock-1st",
                "name": "August Smart Lock (1st Gen)",
                "release": "2014-05",
                "releaseSource": {
                    "zh": "August Home Press Release & Yves Béhar Launch (May 2014)",
                    "en": "August Home Press Release & Yves Béhar Launch (May 2014)"
                },
                "mountingType": {
                    "zh": "北美呆锁尾轴替换内旋钮 (Tailpiece retrofit)",
                    "en": "Replaces thumbturn on standard North American deadbolt tailpiece"
                },
                "dimensionsMm": {
                    "zh": "86 × 86 × 56 mm (Ø86mm 圆形金属机身)",
                    "en": "86 × 86 × 56 mm (Ø86mm round metal chassis)"
                },
                "dimensionSource": "August Smart Lock 1st Gen Manual",
                "torque": "待核 (未公布标准实验室工况值)",
                "torqueCondition": {
                    "zh": "4 节 AA 电池 (官方仅标称适用北美标准死栓)",
                    "en": "4x AA batteries (rated for standard ANSI Grade 1/2 deadbolts)"
                },
                "power": {
                    "zh": "4 节 AA 碱性电池",
                    "en": "4x AA alkaline batteries"
                },
                "connectivity": {
                    "zh": "BLE 4.0 (支持外挂 Wi-Fi Connect 网桥)",
                    "en": "BLE 4.0 (requires external Wi-Fi Connect bridge)"
                },
                "keyChanges": {
                    "zh": "开创北美内旋钮无钥匙后装形态，铝合金旋转外圈",
                    "en": "Pioneered North American interior thumbturn retrofit form factor"
                }
            },
            {
                "id": "august-wi-fi-4th",
                "name": "August Wi-Fi Smart Lock (4th Gen)",
                "release": "2020-05",
                "releaseSource": {
                    "zh": "August Home Official Press Release (May 2020)",
                    "en": "August Home Official Press Release (May 2020)"
                },
                "mountingType": {
                    "zh": "北美呆锁尾轴替换内旋钮 (Tailpiece retrofit)",
                    "en": "Replaces interior thumbturn over deadbolt tailpiece"
                },
                "dimensionsMm": {
                    "zh": "72 × 72 × 54 mm (较上一代体积缩减 45%)",
                    "en": "72 × 72 × 54 mm (45% volume reduction vs 3rd gen)"
                },
                "dimensionSource": "August Wi-Fi Smart Lock Datasheet",
                "torque": "待核 (未公布标准实验室工况值)",
                "torqueCondition": {
                    "zh": "2 节 CR123A 锂电池",
                    "en": "2x CR123A lithium batteries"
                },
                "power": {
                    "zh": "2 节 CR123A 3V 锂电池",
                    "en": "2x CR123A 3V lithium batteries"
                },
                "connectivity": {
                    "zh": "内置 Wi-Fi (无需桥接器), BLE 5.0",
                    "en": "Built-in Wi-Fi (no bridge required), BLE 5.0"
                },
                "keyChanges": {
                    "zh": "体积缩减 45%，内置 Wi-Fi，改用 2 节 CR123A 锂电池供电",
                    "en": "45% smaller chassis, built-in Wi-Fi, powered by 2x CR123A lithium cells"
                }
            }
        ]
    },
    {
        "brand": "Level Home (US Deadbolt)",
        "brandIcon": "/assets/img/brands/level.svg",
        "region": "North America (Hidden Deadbolt Mechanics)",
        "note": "锁体标准与欧洲不同：隐形嵌入北美 54mm 门孔内部，不兼容欧洲插芯锁体",
        "noteEn": "Lock standard differs from Europe: invisible motor inside 54mm door bore, incompatible with Euro mortise",
        "generations": [
            {
                "id": "level-bolt",
                "name": "Level Bolt (初代隐形锁芯体)",
                "release": "2020-06",
                "releaseSource": {
                    "zh": "Level Home Official Launch (Jun 2020) [FCC ID: 2ATY4-C-D11]",
                    "en": "Level Home Official Launch (Jun 2020) [FCC ID: 2ATY4-C-D11]"
                },
                "mountingType": {
                    "zh": "替换北美呆锁内部机芯与方舌 (原装外壳完全保留)",
                    "en": "Replaces interior deadbolt gearbox and bolt (preserves exterior housing)"
                },
                "dimensionsMm": {
                    "zh": "隐藏于 ANSI 54mm 门孔内 (外露零增量)",
                    "en": "Concealed inside ANSI 54mm door bore (zero exterior profile added)"
                },
                "dimensionSource": "Level Bolt Technical Datasheet",
                "torque": "待核 (未公布标准实验室工况值)",
                "torqueCondition": {
                    "zh": "1 节 CR2 锂电池置于方舌内部",
                    "en": "1x CR2 lithium battery inside deadbolt bolt"
                },
                "power": {
                    "zh": "1 节 CR2 3V 锂电池 (隐藏安装在伸缩方舌内)",
                    "en": "1x CR2 3V lithium battery (housed inside deadbolt bolt)"
                },
                "connectivity": {
                    "zh": "BLE 5.0, Apple HomeKit",
                    "en": "BLE 5.0, Apple HomeKit"
                },
                "keyChanges": {
                    "zh": "全球首款将电机、电池与蓝牙完全隐藏进门扇与方舌内部的隐形后装锁",
                    "en": "World's first completely invisible smart lock concealed entirely inside door bore"
                }
            }
        ]
    }
]

# Merge into timeline list
all_brands = [b for b in brands if b['brand'] not in ['SwitchBot', 'LOQED', 'August Home (US Deadbolt)', 'Level Home (US Deadbolt)']]
all_brands.append(switchbot_brand)
all_brands.append(loqed_brand)
for usb in us_brands:
    all_brands.append(usb)

with open('content/catalog/timeline.json', 'w', encoding='utf-8') as f:
    json.dump(all_brands, f, indent=2, ensure_ascii=False)

print(f"Enriched timeline.json! Total brand entries: {len(all_brands)}")
