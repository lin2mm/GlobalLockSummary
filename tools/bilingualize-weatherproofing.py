# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

count = 0
for item in items:
    em = item.get('engineeringMatrix')
    if em:
        wm = em.get('weatherproofingMatrix')
        if wm:
            # epdmGasketSpec
            epdm = wm.get('epdmGasketSpec')
            if epdm and cjk.search(epdm) and not wm.get('epdmGasketSpecEn'):
                wm['epdmGasketSpecZh'] = epdm
                wm['epdmGasketSpecEn'] = "Flame-retardant anti-fungal EPDM silicone weatherseal gasket"
                count += 1
            # saltSprayClass
            ssc = wm.get('saltSprayClass')
            if ssc and cjk.search(ssc) and not wm.get('saltSprayClassEn'):
                wm['saltSprayClassZh'] = ssc
                wm['saltSprayClassEn'] = "ASTM B117 / EN 1670 Grade 4 Corrosion Resistance"

        dtm = em.get('doorThicknessMatrix')
        if dtm:
            for k in ['mountingBoltSpec', 'compatibleDoorRange', 'spindleRequirement']:
                val = dtm.get(k)
                if val and cjk.search(val) and not dtm.get(f"{k}En"):
                    dtm[f"{k}Zh"] = val
                    if k == 'mountingBoltSpec':
                        dtm[f"{k}En"] = "M5 through-bolts (length matched to door thickness)"
                    elif k == 'compatibleDoorRange':
                        dtm[f"{k}En"] = "35 – 55mm nominal door thickness"
                    elif k == 'spindleRequirement':
                        dtm[f"{k}En"] = "8mm square spindle bar"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print(f"Bilingualized weatherproofing & door thickness in {count} items!")
