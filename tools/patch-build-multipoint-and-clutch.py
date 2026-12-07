# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换 multipointKinematics 渲染
old_mpk_render = """              <div><b>🔄 ${lang === 'zh' ? '多点联动门抬把手行程与阻尼 (Multipoint Kinematics)' : 'Multipoint Kinematics & Torque'}:</b> <span style="color: #115e59; font-weight: 600;">抬把手角度: ${escapeHtml(s.engineeringMatrix.multipointKinematics.liftAngle)}</span> · 传动阻尼: ${escapeHtml(s.engineeringMatrix.multipointKinematics.camDriveTorque)}</div>
              <div><b>🔧 ${lang === 'zh' ? '主流五金厂与偏心调节指南' : 'Hardware Vendors & Tuning'}:</b> <span style="color: #134e4a;">${escapeHtml(s.engineeringMatrix.multipointKinematics.majorHardwareVendors)}</span> · ${escapeHtml(s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuide)}</div>"""

new_mpk_render = """              <div><b>🔄 ${lang === 'zh' ? '多点联动门抬把手行程与阻尼 (Multipoint Kinematics)' : 'Multipoint Kinematics & Torque'}:</b> <span style="color: #115e59; font-weight: 600;">${lang === 'zh' ? '抬把手角度: ' : 'Lift Angle: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.liftAngleZh || s.engineeringMatrix.multipointKinematics.liftAngle : s.engineeringMatrix.multipointKinematics.liftAngleEn || s.engineeringMatrix.multipointKinematics.liftAngle)}</span> · ${lang === 'zh' ? '传动阻尼: ' : 'Drive Torque: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.camDriveTorqueZh || s.engineeringMatrix.multipointKinematics.camDriveTorque : s.engineeringMatrix.multipointKinematics.camDriveTorqueEn || s.engineeringMatrix.multipointKinematics.camDriveTorque)}</div>
              <div><b>🔧 ${lang === 'zh' ? '主流五金厂与偏心调节指南' : 'Hardware Vendors & Tuning'}:</b> <span style="color: #134e4a;">${escapeHtml(s.engineeringMatrix.multipointKinematics.majorHardwareVendors)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuideZh || s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuide : s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuideEn || s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuide)}</div>"""

assert old_mpk_render in text, "old_mpk_render not found"
text = text.replace(old_mpk_render, new_mpk_render)

# 2. 替换 emergencyClutchWhitelist 渲染
old_ecw_render = """              <div><b>⚠️ ${lang === 'zh' ? '欧标防反锁应急双离合官方认证白名单' : 'Emergency Dual-Clutch Approved List'}:</b> <span style="color: #991b1b; font-weight: 700;">${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.standard)}</span></div>
              <div style="color: #b91c1c;"><b>官方推荐防锁死锁芯:</b> ${(s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || []).map(m => escapeHtml(m)).join(' · ')}</div>
              <div style="color: #7f1d1d; font-size: 0.7rem; font-style: italic;">${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarning)}</div>"""

new_ecw_render = """              <div><b>⚠️ ${lang === 'zh' ? '欧标防反锁应急双离合官方认证白名单' : 'Emergency Dual-Clutch Approved List'}:</b> <span style="color: #991b1b; font-weight: 700;">${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.standard)}</span></div>
              <div style="color: #b91c1c;"><b>${lang === 'zh' ? '官方推荐防锁死锁芯: ' : 'Approved Clutch Cylinders: '}</b>${(lang === 'zh' ? s.engineeringMatrix.emergencyClutchWhitelist.approvedModelsZh || s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || [] : s.engineeringMatrix.emergencyClutchWhitelist.approvedModelsEn || s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || []).map(m => escapeHtml(m)).join(' · ')}</div>
              <div style="color: #7f1d1d; font-size: 0.7rem; font-style: italic;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarningZh || s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarning : s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarningEn || s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarning)}</div>"""

assert old_ecw_render in text, "old_ecw_render not found"
text = text.replace(old_ecw_render, new_ecw_render)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs multipoint kinematics and clutch whitelist rendering!")
