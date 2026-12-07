# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for item in items:
    em = item.get('engineeringMatrix')
    if em:
        dtm = em.get('doorThicknessMatrix')
        if dtm:
            rp = dtm.get('reinforcementPlate')
            if rp and cjk.search(rp) and not dtm.get('reinforcementPlateEn'):
                dtm['reinforcementPlateZh'] = rp
                dtm['reinforcementPlateEn'] = "Architectural stainless steel reinforcement escutcheon plate"
            br = dtm.get('boltRequirement')
            if br and cjk.search(br) and not dtm.get('boltRequirementEn'):
                dtm['boltRequirementZh'] = br
                dtm['boltRequirementEn'] = "M5 through-bolts cut-to-length based on door thickness"
            sr = dtm.get('spindleRequirement')
            if sr and cjk.search(sr) and not dtm.get('spindleRequirementEn'):
                dtm['spindleRequirementZh'] = sr
                dtm['spindleRequirementEn'] = "8mm square spindle bar"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Updated reinforcement & bolt requirements in gallery.json!")
