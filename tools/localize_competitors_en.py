import json

with open('content/catalog/competitors.json', 'r', encoding='utf-8') as fp:
    competitors = json.load(fp)

# Bilingually refine ratedTorqueNm and connectivity
for c in competitors:
    if c['id'] == 'nuki-smart-lock-ultra':
        c['ratedTorqueNm'] = {
            'zh': '≥ 1.8 N·m (标称工作扭矩)',
            'en': '≥ 1.8 N·m (Nominal working torque)'
        }
    elif c['id'] == 'tedee-pro':
        c['ratedTorqueNm'] = {
            'zh': '≥ 1.8 N·m (峰值堵转可达 2.2 N·m)',
            'en': '≥ 1.8 N·m (Peak stall up to 2.2 N·m)'
        }
    elif c['id'] == 'danalock-v3':
        c['ratedTorqueNm'] = {
            'zh': '≥ 1.5 N·m',
            'en': '≥ 1.5 N·m'
        }
        c['connectivity'] = {
            'zh': 'BLE, Z-Wave Plus, Zigbee, Apple HomeKit (分SKU)',
            'en': 'BLE, Z-Wave Plus, Zigbee, Apple HomeKit (SKU-specific)'
        }
    elif c['id'] == 'yale-linus-l2':
        c['ratedTorqueNm'] = {
            'zh': '≥ 1.6 N·m',
            'en': '≥ 1.6 N·m'
        }
        c['connectivity'] = {
            'zh': 'Wi-Fi (内置), BLE 5.3, Matter over Thread',
            'en': 'Wi-Fi (Native), BLE 5.3, Matter over Thread'
        }

with open('content/catalog/competitors.json', 'w', encoding='utf-8') as fp:
    json.dump(competitors, fp, indent=2, ensure_ascii=False)

print("Updated content/catalog/competitors.json with bilingual fields!")
