# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

metrics_en_translations = {
    "辅助锁舌完全压入行程 6mm · 旋钮直径 42mm": "Auxiliary bolt engagement 6mm · Thumbturn diameter 42mm",
    "水滴旋钮长轴 48mm · 短轴 34mm · 旋转Torque 0.6 N·m": "Teardrop thumbturn major axis 48mm · minor axis 34mm · Torque 0.6 N·m",
    "防撬拉力 ≥10kN · 扣板调节余量 ±2mm · 门缝隙 3-5mm": "Pry resistance ≥10kN · Strike margin ±2mm · Door gap 3-5mm",
    "门缝隙必须 ≤3.5mm · 副舌压入行程 ≥5mm · 扣板垫片调校": "Door gap must be ≤3.5mm · Deadlatch pin travel ≥5mm · Shim alignment",
    "孔径 32mm (1-1/4\") · 门厚 30-45mm (标配) / 45-60mm (加长销)": "Bore 32mm (1-1/4\") · Door 30-45mm (Standard) / 45-60mm (Extended pin)",
    "Backset 60mm · 辅助锁舌完全压入行程 6mm · 旋钮直径 42mm": "Backset 60mm · Aux deadlatch stroke 6mm · Thumbturn dia 42mm",
    "水滴旋钮长轴 48mm · 短轴 34mm · 旋转": "Teardrop major 48mm · minor 34mm · Rotation",
    "防撬拉力": "Pry resistance",
    "扣板调节余量": "Strike margin",
    "门缝隙": "Door gap",
    "副舌压入行程": "Deadlatch pin travel",
    "扣板垫片调校": "Shim calibration",
    "孔径": "Bore",
    "门厚": "Door thickness",
    "标配": "Standard",
    "加长销": "Extended pin",
    "双门极限净距": "Dual gate clearance",
    "锁体厚度": "Case thickness",
    "挡板厚度": "Escutcheon plate thickness",
    "铁管截面": "Steel tube profile",
    "防爆阻燃材质": "Fireproof material",
    "防护半径": "Protection radius",
    "面板开孔": "Faceplate cutout",
    "加固钢板厚": "Reinforcement plate thickness",
    "临界值": "Critical threshold",
    "锁芯开孔": "Cylinder bore",
    "数字锁": "Digital lock",
    "圣保罗": "São Paulo",
    "波哥大": "Bogotá",
    "窄边版": "Narrow stile edition",
    "经典版": "Classic edition",
    "钩舌伸出": "Hook bolt projection",
    "密封压缩量": "Gasket compression",
    "把手上抬力矩": "Handle lift torque",
    "工作电压": "Operating voltage",
    "开孔": "Cutout",
    "整锁面板": "Full escutcheon",
    "十字锁芯截面": "Cross keyway section",
    "三连钢栓直径": "Triple bolt diameter",
    "驱动扭矩": "Drive torque",
    "最低扭矩": "Minimum torque",
    "主流基准": "Mainstream baseline",
    "免打孔选配超长紧固件": "Zero-drill optional long fasteners",
    "圈": "ring",
    "行程": "travel",
    "拨杆数": "Lever count",
    "锁舌伸出": "Bolt throw",
    "钢印": "Engraving",
    "机械解耦扭矩": "Mechanical decoupling torque"
}

for c in cases:
    # 彻底翻译 keyMetricsEn 中的残留中文
    km_en = c.get('keyMetricsEn') or c.get('keyMetrics') or ''
    for zh_word, en_word in metrics_en_translations.items():
        if zh_word in km_en:
            km_en = km_en.replace(zh_word, en_word)
    # 清除任何剩余孤立 CJK
    km_en = re.sub(r'[\u4e00-\u9fff]+', '', km_en).strip()
    c['keyMetricsEn'] = km_en

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

print("Cleaned all CJK from keyMetricsEn in installation-cases.json!")
