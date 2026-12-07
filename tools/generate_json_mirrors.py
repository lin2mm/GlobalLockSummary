import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

pages_data_dir = os.path.join(ROOT, 'content/data/pages')
os.makedirs(pages_data_dir, exist_ok=True)

# Build euro-locks-overview.zh.json
zh_data = {
    "title": "欧洲门锁统计与图片总览 (European Locks Overview)",
    "description": "欧洲主流门锁规格统计、实物图谱与后装智能锁兼容性全景总览，涵盖欧标槽型双锁芯、多点联动锁、瑞士圆柱、北欧五金数据及五金测量模版。",
    "outline": [
        {"level": "h1", "title": "欧洲门锁统计与图片总览"},
        {"level": "h2", "title": "📐 欧洲典型锁芯截面示意图 (按文献数据绘制)"},
        {"level": "h2", "title": "🚪 欧洲 7 大核心锁型入口"},
        {"level": "h2", "title": "📊 欧洲 7 大核心锁型改造设计对照表"},
        {"level": "h3", "title": "📚 深度专题与下沉数据子页 (Sub-pages & Deep References)"},
        {"level": "details", "title": "⚠️ 欧洲紧急逃生与防火门改装安全警示 (Fire & Egress Safety Alert)"},
        {"level": "h3", "title": "📥 欧洲现场锁型测量登记模版 (Lock Measurement Template)"}
    ],
    "corePortals": [
        {"id": "euro-cylinder-mortise", "name": "欧标槽型双锁芯 + 单点插芯", "url": "/zh/locks/euro-cylinder-mortise"},
        {"id": "multipoint-upvc", "name": "欧标锁芯 + 抬把手多点锁", "url": "/zh/locks/multipoint-upvc"},
        {"id": "uk-multipoint", "name": "英国 uPVC / 复合门多点锁", "url": "/zh/locks/multipoint-upvc"},
        {"id": "uk-5-lever-mortice", "name": "英国 5 拨杆防盗插芯锁", "url": "/zh/locks/uk-5-lever-mortice"},
        {"id": "nordic-oval-cylinder", "name": "北欧椭圆锁芯 (斯堪的纳维亚)", "url": "/zh/locks/nordic-oval-cylinder"},
        {"id": "swiss-round-cylinder", "name": "瑞士圆柱锁芯 (RZ Ø22 mm)", "url": "/zh/locks/swiss-round-cylinder"},
        {"id": "uk-oval-cylinder", "name": "英国椭圆锁芯与夜闩", "url": "/zh/locks/uk-oval-cylinder"}
    ],
    "designMatrix": [
        {
            "family": "1. 欧标槽型双锁芯 + 单点插芯",
            "retrofitInterface": "夹紧外露锁芯或卡合内侧旋钮/钥匙；需双向应急锁芯",
            "requiredTorque": "≥ 1.2 N·m (EN 1303 规定锁芯工作扭矩上限 1.5 N·m)",
            "handleLiftRequired": False,
            "strikePocketCheck": "盒深 ≥20mm；确认方舌完全伸出无干涉"
        },
        {
            "family": "2. 欧标锁芯 + 抬把手多点锁",
            "retrofitInterface": "内侧夹持锁芯；电机仅驱动锁芯凸轮上锁/解锁",
            "requiredTorque": "≥ 1.5 N·m (联动机构在多点咬合时阻力偏大)",
            "handleLiftRequired": True,
            "strikePocketCheck": "主扣盒深 ≥20mm；上/下副扣盒深 ≥15mm"
        },
        {
            "family": "3. 英国 uPVC / 复合门多点锁",
            "retrofitInterface": "92mm PZ 长把手面板，电机固定于内侧把手或专用背板",
            "requiredTorque": "≥ 1.5 N·m (克服密封胶条长期挤压阻力)",
            "handleLiftRequired": True,
            "strikePocketCheck": "检查顶部与底部钩舌/滚轮扣盒无下沉卡阻"
        },
        {
            "family": "4. 英国 5 拨杆防盗插芯锁",
            "retrofitInterface": "无外露锁芯；传统后装电机无法夹持，需整体换锁",
            "requiredTorque": "≥ 2.0 N·m (杠杆重型弹簧与 20mm 方舌)",
            "handleLiftRequired": False,
            "strikePocketCheck": "重型木门深开槽 (≥22mm)；防撬盒无形变"
        },
        {
            "family": "5. 北欧椭圆锁芯 (斯堪的纳维亚)",
            "retrofitInterface": "内侧双螺栓贯穿固定专用底板；驱动内侧扁尾轴",
            "requiredTorque": "≥ 1.2 N·m (尾轴旋转扭矩)",
            "handleLiftRequired": False,
            "strikePocketCheck": "盒深 ≥20mm；配合北欧斜舌平滑倒角"
        },
        {
            "family": "6. 瑞士圆柱锁芯 (RZ Ø22 mm)",
            "retrofitInterface": "专用 22mm 圆环夹紧套套住锁芯；或更换模块化替换芯",
            "requiredTorque": "≥ 1.2 N·m (瑞士标准圆柱摩擦阻力)",
            "handleLiftRequired": False,
            "strikePocketCheck": "盒深 ≥20mm；瑞士专用 78mm PZ 锁体"
        },
        {
            "family": "7. 英国椭圆锁芯与夜闩",
            "retrofitInterface": "英式椭圆转接法兰盘；外装夜闩驱动内侧旋钮/拨片",
            "requiredTorque": "≥ 1.5 N·m (夜闩内置重型反冲弹簧)",
            "handleLiftRequired": False,
            "strikePocketCheck": "夜闩挂框扣盒需确保斜舌缩进间隙 ≥3mm"
        }
    ],
    "images": [
        {"src": "/assets/img/diagrams/euro-profile-comparison.svg", "alt": "欧洲典型锁芯截面尺寸对比图 (1:1 同比例示意图)", "type": "schematic_svg"},
        {"src": "/assets/img/gallery/eu-19_real.jpg", "alt": "欧标槽型双锁芯", "type": "real_photo"},
        {"src": "/assets/img/gallery/eu-23_real.webp", "alt": "欧标多点联动锁", "type": "real_photo"},
        {"src": "/assets/img/gallery/eu-24_real.webp", "alt": "英国 5 拨杆插芯锁", "type": "real_photo"},
        {"src": "/assets/img/ui/no-photo.svg", "alt": "暂无实拍图占位符", "type": "ui_placeholder"}
    ],
    "sources": [
        {"name": "DIN 18252:2018-05", "desc": "Profilzylinder für Türschlösser (Euro-profile cylinders for locks)"},
        {"name": "EN 1303:2015", "desc": "Building hardware - Cylinders for locks - Requirements and test methods"},
        {"name": "EN 179 / EN 1125", "desc": "Emergency exit devices & Panic exit devices operated by a horizontal bar"},
        {"name": "SimonsVoss 3061 Data Sheet", "desc": "Digital Cylinder Scandinavian Oval specification"},
        {"name": "ASSA ABLOY / KESO 8000 Omega2", "desc": "Swiss round 22mm cylinder dimensions"}
    ]
}

# Build euro-locks-overview.en.json (Strict 0 CJK)
en_data = {
    "title": "European Locks Technical Overview & Compatibility Matrix",
    "description": "Statistical market distribution, verified photo gallery and retrofit compatibility matrix for European locks, including Euro DIN profile, multipoint locks, Swiss round, and Nordic specifications.",
    "outline": [
        {"level": "h1", "title": "European Locks Overview & Specifications"},
        {"level": "h2", "title": "European Cylinder Cross-Section Comparison (Literature Based)"},
        {"level": "h2", "title": "Top 7 European Lock Families"},
        {"level": "h2", "title": "European Hardware Retrofit Engineering Matrix"},
        {"level": "h3", "title": "Deep Sub-pages & Verified Literature Records"},
        {"level": "details", "title": "Fire & Emergency Egress Safety Alert (EN 179 / EN 1125 Compliance)"},
        {"level": "h3", "title": "Field Lock Measurement Template"}
    ],
    "corePortals": [
        {"id": "euro-cylinder-mortise", "name": "Euro Profile Single Mortise", "url": "/en/locks/euro-cylinder-mortise"},
        {"id": "multipoint-upvc", "name": "Euro Profile Multipoint Lock", "url": "/en/locks/multipoint-upvc"},
        {"id": "uk-multipoint", "name": "UK uPVC & Composite Multipoint", "url": "/en/locks/multipoint-upvc"},
        {"id": "uk-5-lever-mortice", "name": "UK 5-Lever Mortice Lock", "url": "/en/locks/uk-5-lever-mortice"},
        {"id": "nordic-oval-cylinder", "name": "Nordic Oval Cylinder", "url": "/en/locks/nordic-oval-cylinder"},
        {"id": "swiss-round-cylinder", "name": "Swiss Round Profile (RZ 22mm)", "url": "/en/locks/swiss-round-cylinder"},
        {"id": "uk-oval-cylinder", "name": "UK Oval Cylinder & Nightlatch", "url": "/en/locks/uk-oval-cylinder"}
    ],
    "designMatrix": [
        {
            "family": "1. Euro DIN Profile Single Mortise",
            "retrofitInterface": "Clamps onto protruding cylinder body or key/turnpiece; dual clutch required",
            "requiredTorque": "1.2 N.m minimum (EN 1303 specifies max 1.5 N.m operating torque)",
            "handleLiftRequired": False,
            "strikePocketCheck": "Depth 20mm min; verify complete deadbolt throw"
        },
        {
            "family": "2. Euro Profile Multipoint Lock",
            "retrofitInterface": "Internal motor unit rotates key/thumbturn to lock cam only",
            "requiredTorque": "1.5 N.m minimum (to overcome multi-point linkage binding)",
            "handleLiftRequired": True,
            "strikePocketCheck": "Main pocket 20mm; aux pockets 15mm"
        },
        {
            "family": "3. UK uPVC & Composite Multipoint",
            "retrofitInterface": "92mm PZ escutcheon plate; motor attaches via extended backplate",
            "requiredTorque": "1.5 N.m minimum (to overcome weatherseal resistance)",
            "handleLiftRequired": True,
            "strikePocketCheck": "Verify zero sagging in top/bottom roller pockets"
        },
        {
            "family": "4. UK 5-Lever Mortice Lock",
            "retrofitInterface": "No exposed cylinder; add-on clamp motor incompatible; requires full replacement",
            "requiredTorque": "2.0 N.m minimum (heavy lever spring pack)",
            "handleLiftRequired": False,
            "strikePocketCheck": "Heavy timber box pocket depth 22mm min"
        },
        {
            "family": "5. Nordic Oval Cylinder",
            "retrofitInterface": "Dual through-bolts secure dedicated baseplate; connects to tailpiece",
            "requiredTorque": "1.2 N.m minimum (tailpiece rotation torque)",
            "handleLiftRequired": False,
            "strikePocketCheck": "Pocket depth 20mm min; smooth strike chamfer"
        },
        {
            "family": "6. Swiss Round Profile (RZ 22mm)",
            "retrofitInterface": "Specialized 22mm collar clamp ring; or modular replacement cylinder",
            "requiredTorque": "1.2 N.m minimum (Swiss round frictional torque)",
            "handleLiftRequired": False,
            "strikePocketCheck": "Pocket depth 20mm min; Swiss 78mm PZ case"
        },
        {
            "family": "7. UK Oval Cylinder & Nightlatch",
            "retrofitInterface": "UK oval adapter flange; rim lock motor couples to surface thumbturn",
            "requiredTorque": "1.5 N.m minimum (heavy internal rim spring)",
            "handleLiftRequired": False,
            "strikePocketCheck": "Rim strike clearance 3mm min for deadlatch pin"
        }
    ],
    "images": [
        {"src": "/assets/img/diagrams/euro-profile-comparison.svg", "alt": "European cylinder cross section comparison", "type": "schematic_svg"},
        {"src": "/assets/img/gallery/eu-19_real.jpg", "alt": "Euro cylinder mortise lock", "type": "real_photo"},
        {"src": "/assets/img/gallery/eu-23_real.webp", "alt": "Euro multipoint lock", "type": "real_photo"},
        {"src": "/assets/img/gallery/eu-24_real.webp", "alt": "UK 5-lever mortice lock", "type": "real_photo"},
        {"src": "/assets/img/ui/no-photo.svg", "alt": "No photo available placeholder", "type": "ui_placeholder"}
    ],
    "sources": [
        {"name": "DIN 18252:2018-05", "desc": "Profilzylinder für Türschlösser (Euro-profile cylinders for locks)"},
        {"name": "EN 1303:2015", "desc": "Building hardware - Cylinders for locks - Requirements and test methods"},
        {"name": "EN 179 / EN 1125", "desc": "Emergency exit devices & Panic exit devices operated by a horizontal bar"},
        {"name": "SimonsVoss 3061 Data Sheet", "desc": "Digital Cylinder Scandinavian Oval specification"},
        {"name": "ASSA ABLOY / KESO 8000 Omega2", "desc": "Swiss round 22mm cylinder dimensions"}
    ]
}

with open(os.path.join(pages_data_dir, 'euro-locks-overview.zh.json'), 'w', encoding='utf-8') as f:
    json.dump(zh_data, f, indent=2, ensure_ascii=False)

with open(os.path.join(pages_data_dir, 'euro-locks-overview.en.json'), 'w', encoding='utf-8') as f:
    json.dump(en_data, f, indent=2, ensure_ascii=False)

print("Generated euro-locks-overview.zh.json and euro-locks-overview.en.json in content/data/pages/")
