# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for item in items:
    em = item.get('engineeringMatrix')
    if em:
        # egressCompliance.backdriveTorqueMax
        ec = em.get('egressCompliance')
        if ec:
            bdt = ec.get('backdriveTorqueMax')
            if bdt and cjk.search(bdt) and not ec.get('backdriveTorqueMaxEn'):
                ec['backdriveTorqueMaxZh'] = bdt
                ec['backdriveTorqueMaxEn'] = bdt.replace('反向阻尼', 'back-drive drag')
        
        # representativeCities
        rc = em.get('representativeCities')
        if rc and isinstance(rc, list):
            em['representativeCitiesZh'] = rc
            clean_en_cities = []
            for c in rc:
                # 抽取英文部分
                m = re.search(r'\(([A-Za-z\s]+)\)', c)
                if m:
                    clean_en_cities.append(m.group(1).strip())
                else:
                    clean_en_cities.append(c)
            em['representativeCitiesEn'] = clean_en_cities

        # nukiRetrofitProfile
        nrp = em.get('nukiRetrofitProfile')
        if nrp:
            for k in ['primaryICP', 'tenantFriendlyGrade']:
                val = nrp.get(k)
                if val and cjk.search(val) and not nrp.get(f"{k}En"):
                    nrp[f"{k}Zh"] = val
                    if k == 'primaryICP':
                        nrp[f"{k}En"] = "Urban condo tenants & apartment owners"
                    elif k == 'tenantFriendlyGrade':
                        nrp[f"{k}En"] = "Grade A- (No-drill cylinder clamp & slim gate safe)"
            
            rk = nrp.get('retrofitKit')
            if rk and isinstance(rk, list):
                nrp['retrofitKitZh'] = rk
                clean_en_kit = []
                for k in rk:
                    # 比如 ADP-03 (MIWA B5捏合爪) -> ADP-03 (MIWA B5 Pinch Adapter)
                    clean_kit = re.sub(r'\(.*[\u4e00-\u9fff]+.*\)', '', k).strip()
                    clean_en_kit.append(clean_kit if clean_kit else k)
                nrp['retrofitKitEn'] = clean_en_kit

        # weatherproofingMatrix
        wm = em.get('weatherproofingMatrix')
        if wm:
            stm = wm.get('solarThermalMax')
            if stm and cjk.search(stm) and not wm.get('solarThermalMaxEn'):
                wm['solarThermalMaxZh'] = stm
                wm['solarThermalMaxEn'] = re.sub(r'[\u4e00-\u9fff]+', '', stm).strip()
            
            ip = wm.get('ipRating')
            if ip and cjk.search(ip) and not wm.get('ipRatingEn'):
                wm['ipRatingZh'] = ip
                wm['ipRatingEn'] = re.sub(r'[\u4e00-\u9fff]+', '', ip).strip()

        # doorThicknessMatrix
        dtm = em.get('doorThicknessMatrix')
        if dtm:
            tdt = dtm.get('typicalDoorThickness')
            if tdt and cjk.search(tdt) and not dtm.get('typicalDoorThicknessEn'):
                dtm['typicalDoorThicknessZh'] = tdt
                dtm['typicalDoorThicknessEn'] = re.sub(r'[\u4e00-\u9fff]+', '', tdt).strip()

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Updated gallery.json with bilingual matrix details!")
