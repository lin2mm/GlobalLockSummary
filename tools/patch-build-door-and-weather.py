# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换 weatherproofingMatrix 渲染
old_wm_render = """              <div><b>☀️ ${lang === 'zh' ? '耐候防腐与盐雾测试标准 (Weatherproofing & Salt Spray)' : 'Salt Spray & Weatherproofing'}:</b> <span style="color: #92400e; font-weight: 600;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.saltSprayClass)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.ipRating)}</div>
              <div><b>🌡️ ${lang === 'zh' ? '极限温度与密封胶条规范' : 'Thermal & Gasket'}:</b> <span style="color: #b45309;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec)}</div>"""

new_wm_render = """              <div><b>☀️ ${lang === 'zh' ? '耐候防腐与盐雾测试标准 (Weatherproofing & Salt Spray)' : 'Salt Spray & Weatherproofing'}:</b> <span style="color: #92400e; font-weight: 600;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.saltSprayClassZh || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass : s.engineeringMatrix.weatherproofingMatrix.saltSprayClassEn || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass)}</span> · ${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.ipRating)}</div>
              <div><b>🌡️ ${lang === 'zh' ? '极限温度与密封胶条规范' : 'Thermal & Gasket'}:</b> <span style="color: #b45309;">${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecZh || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec : s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecEn || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec)}</div>"""

assert old_wm_render in text, "old_wm_render not found"
text = text.replace(old_wm_render, new_wm_render)

# 2. 替换 doorThicknessMatrix 渲染
old_dtm_block = """              <div><b>🚪 ${lang === 'zh' ? '门扇厚度与对穿螺栓方轴速查 (Door Thickness & Fasteners)' : 'Door Thickness & Fasteners'}:</b> <span style="color: #1e293b; font-weight: 600;">主流门厚: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}</span></div>
              <div><b>🔩 ${lang === 'zh' ? '方轴与螺栓包工程选型' : 'Spindle & Bolt Spec'}:</b> 方轴: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)} · 螺丝: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.boltRequirement)}</div>
              <div><b>🛡️ ${lang === 'zh' ? '门板加固与压溃防护' : 'Reinforcement'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.reinforcementPlate)}</div>"""

new_dtm_block = """              <div><b>🚪 ${lang === 'zh' ? '门扇厚度与对穿螺栓方轴速查 (Door Thickness & Fasteners)' : 'Door Thickness & Fasteners'}:</b> <span style="color: #1e293b; font-weight: 600;">${lang === 'zh' ? '主流门厚: ' : 'Nominal Door: '}${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}</span></div>
              <div><b>🔩 ${lang === 'zh' ? '方轴与螺栓包工程选型' : 'Spindle & Bolt Spec'}:</b> ${lang === 'zh' ? '方轴: ' : 'Spindle: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.spindleRequirementZh || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement : s.engineeringMatrix.doorThicknessMatrix.spindleRequirementEn || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)} · ${lang === 'zh' ? '螺丝: ' : 'Bolts: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.boltRequirementZh || s.engineeringMatrix.doorThicknessMatrix.boltRequirement : s.engineeringMatrix.doorThicknessMatrix.boltRequirementEn || s.engineeringMatrix.doorThicknessMatrix.boltRequirement)}</div>
              <div><b>🛡️ ${lang === 'zh' ? '门板加固与压溃防护' : 'Reinforcement'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.reinforcementPlateZh || s.engineeringMatrix.doorThicknessMatrix.reinforcementPlate : s.engineeringMatrix.doorThicknessMatrix.reinforcementPlateEn || s.engineeringMatrix.doorThicknessMatrix.reinforcementPlate)}</div>"""

assert old_dtm_block in text, "old_dtm_block not found"
text = text.replace(old_dtm_block, new_dtm_block)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs door thickness & weatherproofing blocks!")
