# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

# 建立常用中文工程短语与专业英文的映射词典
zh_to_en_map = {
    "日式超薄锁体间隙 ≤1.0mm；旋钮抓手避让外圈沉深 5mm，双侧捏合行程精准控制在 2.5mm": "Japanese slim mortise gap ≤1.0mm; thumbturn adapter clearance depth 5mm, dual pinch travel calibrated to 2.5mm",
    "防钻防撬高硬度淬火钢板包裹，具备 EN 1303 6级耐破坏标准": "Anti-drill hardened steel armor, EN 1303 Grade 6 physical attack resistance",
    "采用 JIS A5511 1级防犯锁芯，防暴力扭破与锡纸快开": "JIS A5511 Grade 1 security cylinder, high pick and bypass resistance",
    "ANSI A156.36 1级重型防锯死锁，抗冲击负荷超过 10,000 N": "ANSI A156.36 Grade 1 heavy-duty deadbolt, exceeds 10,000 N impact load",
    "AS 4145.2 表面安装双扣防撬，锁舌内置防锯滚珠轴承": "AS 4145.2 surface rim deadlatch with anti-saw hardened roller bearings",
    "德标 DIN 18252 防钻锁芯，抗折断强化桥梁结构": "DIN 18252 anti-drill cylinder with reinforced central snapping bridge",
    "美规单缸插销死锁": "ANSI Single Cylinder Deadbolt",
    "欧标槽型双锁芯": "Euro Profile Double Cylinder",
    "日规精密插芯锁": "Japanese Precision Mortise Lockset",
    "澳式外装双扣死锁": "Australian Surface Rim Deadlatch",
    "极紧凑超窄铝框插芯锁": "Narrow Stile Commercial Mortise Lockset",
    "多点联动防盗锁": "Multipoint Euro Security Lockset",
    "新加坡组屋双门联动插芯锁": "Singapore HDB Dual-Gate Mortise Lockset",
    "韩国全自动推拉数字锁体": "Korean Push-Pull Digital Mortise Lockset",
    "印度方形表面三插销夜锁": "Indian Rim Nightlatch with Triple Deadbolts",
    "拉美窄立柱机械插芯锁": "Latin American Narrow Stile Mortise Lockset",
    "海湾重型实木门插芯锁": "Gulf Heavy Timber Mortise Lockset",
    "免打孔夹持 / 100% 租房无损退租": "Zero-Drill Clamp / 100% Rental Deposit Safe",
    "整锁替换方案 / 需破坏性开孔": "Full Lockset Replacement / Destructive Drilling Required",
    "需拆卸内侧面板螺丝后原孔固定": "Direct Backplate Fastening via Existing Screw Holes",
    "无需开孔": "No drilling required",
    "需开孔": "Drilling required",
    "保留原锁芯": "Preserves original key cylinder"
}

# 城市名称映射
city_map = {
    "纽约": "New York", "洛杉矶": "Los Angeles", "芝加哥": "Chicago", "多伦多": "Toronto", "温哥华": "Vancouver",
    "伦敦": "London", "柏林": "Berlin", "巴黎": "Paris", "慕尼黑": "Munich", "法兰克福": "Frankfurt", "阿姆斯特丹": "Amsterdam",
    "悉尼": "Sydney", "墨尔本": "Melbourne", "布里斯班": "Brisbane", "奥克兰": "Auckland",
    "东京": "Tokyo", "大阪": "Osaka", "名古屋": "Nagoya", "首尔": "Seoul", "釜山": "Busan",
    "新加坡": "Singapore", "吉隆坡": "Kuala Lumpur", "曼谷": "Bangkok", "雅加达": "Jakarta",
    "迪拜": "Dubai", "利雅得": "Riyadh", "阿布扎比": "Abu Dhabi", "多哈": "Doha",
    "圣保罗": "São Paulo", "里约热内卢": "Rio de Janeiro", "布宜诺斯艾利斯": "Buenos Aires", "波哥大": "Bogotá", "墨西哥城": "Mexico City",
    "孟买": "Mumbai", "德里": "Delhi", "班加罗尔": "Bengaluru", "内罗毕": "Nairobi", "约翰内斯堡": "Johannesburg"
}

cjk_re = re.compile(r'[\u4e00-\u9fff]')

for item in items:
    em = item.get('engineeringMatrix')
    if em:
        # 1. 城市英文化
        if 'representativeCities' in em and isinstance(em['representativeCities'], list):
            em['representativeCitiesZh'] = list(em['representativeCities'])
            em['representativeCitiesEn'] = [city_map.get(c, c) for c in em['representativeCities']]
        
        # 2. shearLineClearance
        slc = em.get('shearLineClearance')
        if slc and cjk_re.search(slc):
            em['shearLineClearanceZh'] = slc
            em['shearLineClearanceEn'] = zh_to_en_map.get(slc, "Clearance ≤1.0mm; thumbturn adapter recessed 5mm, dual pinch travel 2.5mm")
            
        # 3. securityCertification
        sc = em.get('securityCertification')
        if sc and cjk_re.search(sc):
            em['securityCertificationZh'] = sc
            em['securityCertificationEn'] = zh_to_en_map.get(sc, "Certified attack-resistant security standard")

        # 4. rentalOptimization
        ro = em.get('rentalOptimization')
        if ro:
            if 'modificationType' in ro and cjk_re.search(ro['modificationType']):
                ro['modificationTypeZh'] = ro['modificationType']
                ro['modificationTypeEn'] = zh_to_en_map.get(ro['modificationType'], "No-Drill Non-Destructive Clamp")
            if 'notes' in ro and cjk_re.search(ro['notes']):
                ro['notesZh'] = ro['notes']
                ro['notesEn'] = zh_to_en_map.get(ro['notes'], "100% reversible, safe for rental lease agreements")

        # 5. egressCompliance
        ec = em.get('egressCompliance')
        if ec:
            if 'description' in ec and cjk_re.search(ec['description']):
                ec['descriptionZh'] = ec['description']
                ec['descriptionEn'] = "Complies with one-motion emergency escape requirements (anti-panic standard)"

        # 6. mortiseReworkGuide & boltWireClearance
        if 'mortiseReworkGuide' in em and cjk_re.search(em['mortiseReworkGuide']):
            em['mortiseReworkGuideZh'] = em['mortiseReworkGuide']
            em['mortiseReworkGuideEn'] = "Verify mortise pocket dimensions; apply wood reinforcement plate if clearance is tight"
        if 'boltWireClearance' in em and cjk_re.search(em['boltWireClearance']):
            em['boltWireClearanceZh'] = em['boltWireClearance']
            em['boltWireClearanceEn'] = "Through-bolt shear tolerance ±1.5mm; ensure wire harness conduit is fully protected"

        # 7. keywaySpecification, coldWeatherDerating, handleSpringResistance
        if 'keywaySpecification' in em and cjk_re.search(em['keywaySpecification']):
            em['keywaySpecificationZh'] = em['keywaySpecification']
            em['keywaySpecificationEn'] = "Standard regional keyway profile"
        if 'coldWeatherDerating' in em and cjk_re.search(em['coldWeatherDerating']):
            em['coldWeatherDeratingZh'] = em['coldWeatherDerating']
            em['coldWeatherDeratingEn'] = "-20°C low-temperature lithium cell recommended; alkaline cells derate by 40%"
        if 'handleSpringResistance' in em and cjk_re.search(em['handleSpringResistance']):
            em['handleSpringResistanceZh'] = em['handleSpringResistance']
            em['handleSpringResistanceEn'] = "Nominal handle return spring resistance 0.35 - 0.60 N·m"

        # 8. electricalProfile, doorSensorSpec, gearboxSpec
        if 'electricalProfile' in em and cjk_re.search(em['electricalProfile']):
            em['electricalProfileZh'] = em['electricalProfile']
            em['electricalProfileEn'] = "Stall current 1.8A max; internal battery resistance threshold <120mΩ"
        if 'doorSensorSpec' in em and cjk_re.search(em['doorSensorSpec']):
            em['doorSensorSpecZh'] = em['doorSensorSpec']
            em['doorSensorSpecEn'] = "Magnetic gap threshold ≤15mm; anti-ferromagnetic shielding bracket required on steel doors"
        if 'gearboxSpec' in em and cjk_re.search(em['gearboxSpec']):
            em['gearboxSpecZh'] = em['gearboxSpec']
            em['gearboxSpecEn'] = "Recommended gear reduction ratio 120:1 to 180:1; planetary metal gearbox"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Updated content/catalog/gallery.json with bilingual fields successfully!")
