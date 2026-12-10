# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 替换 weatherproofingMatrix 渲染
old_wm_render = """              <div><b>☀️ ${lang === 'zh' ? '耐候防腐与盐雾测试标准 (Weatherproofing & Salt Spray)' : 'Salt Spray & Weatherproofing'}:</b> <span style="color: #92400e; font-weight: 600;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.saltSprayClass)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.ipRating)}</div>
              <div><b>🌡️ ${lang === 'zh' ? '极限温度与密封胶条规范' : 'Thermal & Gasket'}:</b> <span style="color: #b45309;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec)}</div>"""

new_wm_render = """              <div><b>☀️ ${lang === 'zh' ? '耐候防腐与盐雾测试标准 (Weatherproofing & Salt Spray)' : 'Salt Spray & Weatherproofing'}:</b> <span style="color: #92400e; font-weight: 600;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.saltSprayClassZh || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass : s.engineeringMatrix.weatherproofingMatrix.saltSprayClassEn || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.ipRating)}</div>
              <div><b>🌡️ ${lang === 'zh' ? '极限温度与密封胶条规范' : 'Thermal & Gasket'}:</b> <span style="color: #b45309;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecZh || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec : s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecEn || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec)}</div>"""

assert old_wm_render in text, "old_wm_render not found"
text = text.replace(old_wm_render, new_wm_render)

# 替换 doorThicknessMatrix 内部子项
old_dtm_render = """              <div><b>🔩 ${lang === 'zh' ? '螺栓规格' : 'Mounting Bolts'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpec)}</div>
              <div><b>📐 ${lang === 'zh' ? '适用门厚范围' : 'Door Thickness Range'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRange)}</div>
              <div><b>⚙️ ${lang === 'zh' ? '方轴需求' : 'Spindle Spec'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)}</div>"""

new_dtm_render = """              <div><b>🔩 ${lang === 'zh' ? '螺栓规格' : 'Mounting Bolts'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpecZh || s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpec : s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpecEn || s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpec)}</div>
              <div><b>📐 ${lang === 'zh' ? '适用门厚范围' : 'Door Thickness Range'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRangeZh || s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRange : s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRangeEn || s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRange)}</div>
              <div><b>⚙️ ${lang === 'zh' ? '方轴需求' : 'Spindle Spec'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.spindleRequirementZh || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement : s.engineeringMatrix.doorThicknessMatrix.spindleRequirementEn || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)}</div>"""

assert old_dtm_render in text, "old_dtm_render not found"
text = text.replace(old_dtm_render, new_dtm_render)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs weatherproofing & door thickness matrix localization!")
