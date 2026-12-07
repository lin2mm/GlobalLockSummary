# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换三级实装图中的 alt 和 caption
old_img_alt1 = 'alt="${escapeHtml(sTitle)} 实际安装案例"'
new_img_alt1 = 'alt="${escapeHtml(sTitle)} ${lang === \'zh\' ? \'实际安装案例\' : \'Real Field Installation\'}"'
text = text.replace(old_img_alt1, new_img_alt1)

old_img_alt2 = 'alt="${escapeHtml(sTitle)} 原理与安装打孔图"'
new_img_alt2 = 'alt="${escapeHtml(sTitle)} ${lang === \'zh\' ? \'原理与安装打孔图\' : \'Schematic & Template Blueprint\'}"'
text = text.replace(old_img_alt2, new_img_alt2)

# 2. 替换 features / caption 展现
old_caption = '<p class="lock-detail-sample__caption" style="background: #f8fafc; margin: 0; padding: 6px 8px; border-top: 1px solid #e2e8f0;">${escapeHtml(s.features || \'\')}</p>'
new_caption = '<p class="lock-detail-sample__caption" style="background: #f8fafc; margin: 0; padding: 6px 8px; border-top: 1px solid #e2e8f0;">${escapeHtml((lang === \'zh\' ? s.features : (s.featuresEn || s.features)) || \'\')}</p>'
text = text.replace(old_caption, new_caption)

# 3. 替换 第三层工序流程下面的三个 span
old_three_spans = """          <div style="display: flex; gap: 15px; margin-top: 10px; font-size: 0.78rem; color: #64748b;">
            <span>📐 建议门缝间隙: <b>${escapeHtml(s.installationGuide.recommendedClearance)}</b></span>
            <span>⚡ 最低电机扭矩: <b>${escapeHtml(s.installationGuide.requiredTorque)}</b></span>
            <span>📄 打样模板编号: <b>${escapeHtml(s.installationGuide.drillingTemplate)}</b></span>
          </div>"""

new_three_spans = """          <div style="display: flex; gap: 15px; margin-top: 10px; font-size: 0.78rem; color: #64748b; flex-wrap: wrap;">
            <span>📐 ${lang === 'zh' ? '建议门缝间隙' : 'Recommended Clearance'}: <b>${escapeHtml(s.installationGuide.recommendedClearance)}</b></span>
            <span>⚡ ${lang === 'zh' ? '最低电机扭矩' : 'Required Stall Torque'}: <b>${escapeHtml(s.installationGuide.requiredTorque)}</b></span>
            <span>📄 ${lang === 'zh' ? '打样模板编号' : 'Drilling Template ID'}: <b>${escapeHtml(s.installationGuide.drillingTemplate)}</b></span>
          </div>"""

if old_three_spans in text:
    text = text.replace(old_three_spans, new_three_spans)

# 4. 替换 Nuki 加装指数卡片中的中文词汇 (预计施工耗时: xx 分钟)
old_install_time = "· 预计施工耗时: ${s.engineeringMatrix.nukiRetrofitProfile.installationTimeMin} 分钟"
new_install_time = "· ${lang === 'zh' ? '预计施工耗时: ' + s.engineeringMatrix.nukiRetrofitProfile.installationTimeMin + ' 分钟' : 'Est. Install: ' + s.engineeringMatrix.nukiRetrofitProfile.installationTimeMin + ' mins'}"
if old_install_time in text:
    text = text.replace(old_install_time, new_install_time)

old_nuki_score = "★ 指数: ${s.engineeringMatrix.nukiRetrofitProfile.nukiRetrofitScore}/100"
new_nuki_score = "★ ${lang === 'zh' ? '加装指数' : 'Fit Score'}: ${s.engineeringMatrix.nukiRetrofitProfile.nukiRetrofitScore}/100"
if old_nuki_score in text:
    text = text.replace(old_nuki_score, new_nuki_score)

# 5. 替换 门板厚度与紧固件
old_door_fasteners = """          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #0ea5e9; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
              <b>🚪 ${lang === 'zh' ? '门扇厚度与对穿螺栓方轴速查 (Door Thickness & Fasteners)' : 'Door Thickness & Fasteners'}:</b>
              <span style="font-size: 0.72rem; color: #0369a1; font-weight: 600;">主流门厚: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}</span>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 6px; font-size: 0.72rem; color: #334155;">
              <div><b>🔩 螺栓规格:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpec)}</div>
              <div><b>📐 适用门厚范围:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRange)}</div>
              <div><b>⚙️ 方轴需求:</b> 方轴: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)}</div>
            </div>
          </div>"""

new_door_fasteners = """          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #0ea5e9; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
              <b>🚪 ${lang === 'zh' ? '门扇厚度与对穿螺栓方轴速查 (Door Thickness & Fasteners)' : 'Door Thickness & Fasteners'}:</b>
              <span style="font-size: 0.72rem; color: #0369a1; font-weight: 600;">${lang === 'zh' ? '主流门厚' : 'Nominal Door'}: ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}</span>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 6px; font-size: 0.72rem; color: #334155;">
              <div><b>🔩 ${lang === 'zh' ? '螺栓规格' : 'Mounting Bolts'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.mountingBoltSpec)}</div>
              <div><b>📐 ${lang === 'zh' ? '适用门厚范围' : 'Door Thickness Range'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.compatibleDoorRange)}</div>
              <div><b>⚙️ ${lang === 'zh' ? '方轴需求' : 'Spindle Spec'}:</b> ${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)}</div>
            </div>
          </div>"""

if old_door_fasteners in text:
    text = text.replace(old_door_fasteners, new_door_fasteners)

# 6. 替换多点联动门抬把手参数
old_multipoint = """          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #e11d48; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
              <b>🪟 ${lang === 'zh' ? '多点联动门抬把手行程与阻尼 (Multipoint Kinematics)' : 'Multipoint Kinematics & Handle Angle'}:</b>
              <span style="font-size: 0.72rem; color: #be123c; font-weight: 600;">抬把手角度: ${escapeHtml(s.engineeringMatrix.multipointKinematics.liftAngle)}</span>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 6px; font-size: 0.72rem; color: #334155;">
              <div><b>💪 抬把手预紧力矩:</b> ${escapeHtml(s.engineeringMatrix.multipointKinematics.preCompressionTorque)}</div>
              <div><b>📏 锁点伸出行程:</b> ${escapeHtml(s.engineeringMatrix.multipointKinematics.throwDistance)}</div>
              <div><b>⚠️ 电机驱动难点:</b> ${escapeHtml(s.engineeringMatrix.multipointKinematics.gearDriveLimitation)}</div>
            </div>
          </div>"""

new_multipoint = """          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #e11d48; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
              <b>🪟 ${lang === 'zh' ? '多点联动门抬把手行程与阻尼 (Multipoint Kinematics)' : 'Multipoint Kinematics & Handle Angle'}:</b>
              <span style="font-size: 0.72rem; color: #be123c; font-weight: 600;">${lang === 'zh' ? '抬把手角度' : 'Lift Angle'}: ${escapeHtml(s.engineeringMatrix.multipointKinematics.liftAngle)}</span>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 6px; font-size: 0.72rem; color: #334155;">
              <div><b>💪 ${lang === 'zh' ? '抬把手预紧力矩' : 'Pre-compression Torque'}:</b> ${escapeHtml(s.engineeringMatrix.multipointKinematics.preCompressionTorque)}</div>
              <div><b>📏 ${lang === 'zh' ? '锁点伸出行程' : 'Shoot-bolt Travel'}:</b> ${escapeHtml(s.engineeringMatrix.multipointKinematics.throwDistance)}</div>
              <div><b>⚠️ ${lang === 'zh' ? '电机驱动难点' : 'Motor Actuator Challenge'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.gearDriveLimitation : (s.engineeringMatrix.multipointKinematics.gearDriveLimitationEn || s.engineeringMatrix.multipointKinematics.gearDriveLimitation))}</div>
            </div>
          </div>"""

if old_multipoint in text:
    text = text.replace(old_multipoint, new_multipoint)

# 7. 替换 官方推荐防锁死锁芯 whitelist
old_whitelist = """          <div style="background: #ecfdf5; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #059669; margin-bottom: 6px; font-size: 0.73rem; color: #065f46;">
            <div><b>${lang === 'zh' ? '欧标防反锁应急双离合官方认证白名单' : 'Approved Emergency Clutch Cylinders'}:</b> <span>${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.certificationStandard)}</span></div>
            <div style="margin-top: 2px;"><b>官方推荐防锁死锁芯:</b> ${(s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || []).map(m => `<code>${escapeHtml(m)}</code>`).join(' ')}</div>
            <div style="margin-top: 2px; color: #047857;">${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.notes)}</div>
          </div>"""

new_whitelist = """          <div style="background: #ecfdf5; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #059669; margin-bottom: 6px; font-size: 0.73rem; color: #065f46;">
            <div><b>${lang === 'zh' ? '欧标防反锁应急双离合官方认证白名单' : 'Approved Emergency Dual-Clutch Cylinders'}:</b> <span>${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.certificationStandard)}</span></div>
            <div style="margin-top: 2px;"><b>${lang === 'zh' ? '官方推荐防锁死锁芯' : 'Verified Cylinders'}:</b> ${(s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || []).map(m => `<code>${escapeHtml(m)}</code>`).join(' ')}</div>
            <div style="margin-top: 2px; color: #047857;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.emergencyClutchWhitelist.notes : (s.engineeringMatrix.emergencyClutchWhitelist.notesEn || s.engineeringMatrix.emergencyClutchWhitelist.notes))}</div>
          </div>"""

if old_whitelist in text:
    text = text.replace(old_whitelist, new_whitelist)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs lockPage fully localized!")
