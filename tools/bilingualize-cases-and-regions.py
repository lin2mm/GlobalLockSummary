# -*- coding: utf-8 -*-
import json
import re

cjk = re.compile(r'[\u4e00-\u9fff]')

# 1. 净化 installation-cases.json lockFamilyName
with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

for c in cases:
    lfn = c.get('lockFamilyName')
    if lfn and cjk.search(lfn) and not c.get('lockFamilyNameEn'):
        c['lockFamilyNameZh'] = lfn
        # 对应英文
        en_map = {
            "美标单缸死锁": "ANSI Single Cylinder Deadbolt",
            "欧标插芯锁": "Euro Profile Mortise Lock",
            "日标插芯锁体": "Japanese Mortise Lock Case",
            "澳式外装双扣死锁": "Australian Surface Rim Deadlatch",
            "多点联动防盗门锁": "Multipoint Euro Security Lock",
            "新加坡铁闸双门联动锁": "Singapore HDB Dual-Gate Mortise",
            "拉美极窄背距插芯锁": "Latin American Narrow Stile Mortise",
            "英标重型插芯锁": "British Heavy-Duty Mortise Lock",
            "印度方形外装三插销锁": "Indian Rim Triple Deadbolt",
            "圆柱形执手锁": "Cylindrical Bored Lever",
            "韩规推拉全自动锁": "Korean Push-Pull Mortise",
            "英标5拨杆防盗插芯锁": "UK 5-Lever Mortice",
            "美标单插销死锁": "ANSI Deadbolt",
            "表面安装夜闩锁": "Rim Nightlatch",
            "挂锁与搭扣锁": "Padlock & Hasps"
        }
        c['lockFamilyNameEn'] = en_map.get(lfn, "Standard Lock Family")

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

# 2. 净化 gallery.json region
with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    gallery = json.load(f)

for g in gallery:
    r = g.get('region')
    if r and cjk.search(r) and not g.get('regionEn'):
        g['regionZh'] = r
        g['regionEn'] = re.sub(r'[\u4e00-\u9fff]+', '', r).strip() or "Standard Region"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(gallery, f, ensure_ascii=False, indent=2)

print("Purged lockFamilyName & region across JSONs!")
