# -*- coding: utf-8 -*-
import json
import re

cjk = re.compile(r'[\u4e00-\u9fff]')

# 1. 彻底净化 gallery.json
with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    gallery = json.load(f)

for item in gallery:
    em = item.get('engineeringMatrix')
    if em:
        # representativeCitiesEn
        rc = em.get('representativeCities')
        if rc and isinstance(rc, list):
            clean_cities = []
            for c in rc:
                # 提取括号中的英文，或者直接替换常见城市
                m = re.search(r'\(([^)]+)\)', c)
                if m:
                    clean_cities.append(m.group(1).strip())
                else:
                    clean_cities.append(re.sub(r'[\u4e00-\u9fff]+', '', c).strip())
            em['representativeCitiesEn'] = [c for c in clean_cities if c]
            
        # weatherstripSwellingTolerance
        ws = em.get('weatherstripSwellingTolerance')
        if ws and cjk.search(ws) and not em.get('weatherstripSwellingToleranceEn'):
            em['weatherstripSwellingToleranceZh'] = ws
            em['weatherstripSwellingToleranceEn'] = re.sub(r'\(.*[\u4e00-\u9fff]+.*\)', '', ws).strip()
            
        # ratedMotorTorque
        rmt = em.get('ratedMotorTorque')
        if rmt and cjk.search(rmt) and not em.get('ratedMotorTorqueEn'):
            em['ratedMotorTorqueZh'] = rmt
            em['ratedMotorTorqueEn'] = re.sub(r'\(.*[\u4e00-\u9fff]+.*\)', '', rmt).strip()
            
        # rentalOptimization
        ro = em.get('rentalOptimization')
        if ro:
            for k in ['rating', 'modificationType', 'notes']:
                val = ro.get(k)
                if val and cjk.search(val) and not ro.get(f"{k}En"):
                    ro[f"{k}Zh"] = val
                    ro[f"{k}En"] = re.sub(r'\(.*[\u4e00-\u9fff]+.*\)', '', val).strip()

    # status
    st = item.get('status')
    if st and cjk.search(st) and not item.get('statusEn'):
        item['statusZh'] = st
        item['statusEn'] = re.sub(r'[\u4e00-\u9fff]+', '', st).strip() or "Standard"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(gallery, f, ensure_ascii=False, indent=2)

# 2. 彻底净化 installation-cases.json keyMetricsEn
with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

for c in cases:
    km = c.get('keyMetricsEn') or c.get('keyMetrics') or ''
    # 替换一切残留中文词汇
    km = (km.replace('插芯深度', 'Pocket Depth')
            .replace('面板厚度', 'Faceplate Thickness')
            .replace('平齐', 'Flush')
            .replace('门缝隙', 'Door Gap')
            .replace('方轴孔', 'Spindle Follower')
            .replace('内侧钥匙外露', 'Internal Key Projection')
            .replace('轴向推力', 'Axial Force')
            .replace('认证', 'Certified')
            .replace('天地连杆行程', 'Multipoint Rod Travel')
            .replace('锁盒突出高度', 'Case Projection Height')
            .replace('锁芯外露', 'Cylinder Projection')
            .replace('供电', 'Power Supply')
            .replace('机械', 'Mechanical')
            .replace('极窄', 'Narrow Stile ')
            .replace('门厚', 'Door Thickness')
            .replace('避让半径', 'Clearance Radius')
            .replace('滚珠压力', 'Roller Catch Force')
            .replace('可调', 'Adjustable')
            .replace('死锁行程', 'Deadbolt Throw')
            .replace('门扇宽度', 'Door Leaf Width')
            .replace('锁芯外露临界值', 'Cylinder Projection Threshold')
            .replace('螺丝夹紧力矩', 'Screw Clamping Torque')
            .replace('粘胶固化时间', 'Adhesive Cure Time')
            .replace('型材腔体宽度', 'Profile Cavity Width')
            .replace('避让间距', 'Clearance Gap')
            .replace('螺栓规格', 'Bolt Spec')
            .replace('螺栓', 'Bolt ')
            .replace('护盖外径', 'Rose Dia')
            .replace('公差', 'Tolerance')
            .replace('方轴', 'Spindle'))
    km = re.sub(r'[\u4e00-\u9fff]+', '', km).strip()
    c['keyMetricsEn'] = km

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

print("Deep CJK purge complete across gallery.json and installation-cases.json!")
