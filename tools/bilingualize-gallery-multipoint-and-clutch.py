# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for item in items:
    em = item.get('engineeringMatrix')
    if em:
        # 1. multipointKinematics
        mpk = em.get('multipointKinematics')
        if mpk:
            if 'liftAngle' in mpk and cjk.search(mpk['liftAngle']):
                mpk['liftAngleZh'] = mpk['liftAngle']
                mpk['liftAngleEn'] = mpk['liftAngle'].replace('向上抬把手行程', 'Upward handle stroke')
            if 'camDriveTorque' in mpk and cjk.search(mpk['camDriveTorque']):
                mpk['camDriveTorqueZh'] = mpk['camDriveTorque']
                mpk['camDriveTorqueEn'] = "Drive resistance 0.35 - 0.60 N·m"
            if 'fieldAdjustmentGuide' in mpk and cjk.search(mpk['fieldAdjustmentGuide']):
                mpk['fieldAdjustmentGuideZh'] = mpk['fieldAdjustmentGuide']
                mpk['fieldAdjustmentGuideEn'] = "Adjust eccentric strike plate cams using hex key to reduce latch binding"
        
        # 2. emergencyClutchWhitelist
        ecw = em.get('emergencyClutchWhitelist')
        if ecw:
            if 'lockoutRiskWarning' in ecw and cjk.search(ecw['lockoutRiskWarning']):
                ecw['lockoutRiskWarningZh'] = ecw['lockoutRiskWarning']
                ecw['lockoutRiskWarningEn'] = "CRITICAL: Never install retrofit motor over a non-emergency clutch cylinder. A dead battery or motor jam will permanently lock out occupants."
            if 'approvedModels' in ecw and isinstance(ecw['approvedModels'], list):
                ecw['approvedModelsZh'] = ecw['approvedModels']
                ecw['approvedModelsEn'] = [re.sub(r'[\u4e00-\u9fff]+', '', m).strip() for m in ecw['approvedModels']]

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Updated multipoint kinematics and clutch whitelist in gallery.json!")
