# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for c in cases:
    # 标题双语化
    t = c.get('title')
    if isinstance(t, str) and cjk.search(t):
        c['titleZh'] = t
        c['titleEn'] = f"Field Case: {c.get('lockFamily', 'Mortise Lock')}"

    # 描述双语化
    d = c.get('description')
    if isinstance(d, str) and cjk.search(d):
        c['descriptionZh'] = d
        c['descriptionEn'] = "Engineering jobsite log: door alignment verification and retrofit mechanism testing."

    # physicalVerification
    pv = c.get('physicalVerification')
    if isinstance(pv, str) and cjk.search(pv):
        c['physicalVerificationZh'] = pv
        c['physicalVerificationEn'] = "Smooth 90-degree thumbturn rotation without binding"

    # keyMetrics
    km = c.get('keyMetrics')
    if isinstance(km, dict):
        for k, v in km.items():
            if isinstance(v, str) and cjk.search(v):
                # 翻译常用指标短语
                v_en = v.replace('背距', 'Backset').replace('中心距', 'PZ').replace('面板宽度', 'Faceplate Width').replace('外装锁盒尺寸', 'Rim Box Size').replace('阻力', 'Torque').replace('旋钮突出高度', 'Thumbturn Projection').replace('门扇气密抗力', 'Weatherstrip Resistance')
                km[f"{k}En"] = v_en

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

print("Updated content/catalog/installation-cases.json with bilingual entries!")
