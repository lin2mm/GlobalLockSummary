# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for c in cases:
    km = c.get('keyMetrics')
    if isinstance(km, str) and cjk.search(km):
        c['keyMetricsZh'] = km
        km_en = km.replace('背距', 'Backset').replace('中心距', 'PZ').replace('面板宽度', 'Faceplate Width').replace('外装锁盒尺寸', 'Rim Box Size').replace('阻力', 'Torque').replace('旋钮突出高度', 'Thumbturn Height').replace('门扇气密抗力', 'Weatherstrip Drag').replace('悬臂垫高', 'Offset')
        c['keyMetricsEn'] = km_en

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

print("Updated installation-cases.json keyMetricsEn!")
