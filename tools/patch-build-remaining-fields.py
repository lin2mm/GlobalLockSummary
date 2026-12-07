# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. backdriveTorqueMax
old_bdt = "${escapeHtml(s.engineeringMatrix.egressCompliance.backdriveTorqueMax)}"
new_bdt = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.backdriveTorqueMaxZh || s.engineeringMatrix.egressCompliance.backdriveTorqueMax : s.engineeringMatrix.egressCompliance.backdriveTorqueMaxEn || s.engineeringMatrix.egressCompliance.backdriveTorqueMax)}"
if old_bdt in text:
    text = text.replace(old_bdt, new_bdt)

# 2. primaryICP
old_icp = "${escapeHtml(s.engineeringMatrix.nukiRetrofitProfile.primaryICP || 'N/A')}"
new_icp = "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.primaryICPZh || s.engineeringMatrix.nukiRetrofitProfile.primaryICP : s.engineeringMatrix.nukiRetrofitProfile.primaryICPEn || s.engineeringMatrix.nukiRetrofitProfile.primaryICP) || 'N/A')}"
if old_icp in text:
    text = text.replace(old_icp, new_icp)

# 3. tenantFriendlyGrade
old_tfg = "${escapeHtml(s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGrade || 'N/A')}"
new_tfg = "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGradeZh || s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGrade : s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGradeEn || s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGrade) || 'N/A')}"
if old_tfg in text:
    text = text.replace(old_tfg, new_tfg)

# 4. retrofitKit
old_rfk = "${escapeHtml((s.engineeringMatrix.nukiRetrofitProfile.retrofitKit || []).join(' + '))}"
new_rfk = "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.retrofitKitZh || s.engineeringMatrix.nukiRetrofitProfile.retrofitKit || [] : s.engineeringMatrix.nukiRetrofitProfile.retrofitKitEn || s.engineeringMatrix.nukiRetrofitProfile.retrofitKit || []).join(' + '))}"
if old_rfk in text:
    text = text.replace(old_rfk, new_rfk)

# 5. solarThermalMax
old_stm = "${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}"
new_stm = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.solarThermalMaxZh || s.engineeringMatrix.weatherproofingMatrix.solarThermalMax : s.engineeringMatrix.weatherproofingMatrix.solarThermalMaxEn || s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}"
if old_stm in text:
    text = text.replace(old_stm, new_stm)

# 6. ipRating
old_ip = "${escapeHtml(s.engineeringMatrix.weatherproofingMatrix.ipRating)}"
new_ip = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.ipRatingZh || s.engineeringMatrix.weatherproofingMatrix.ipRating : s.engineeringMatrix.weatherproofingMatrix.ipRatingEn || s.engineeringMatrix.weatherproofingMatrix.ipRating)}"
if old_ip in text:
    text = text.replace(old_ip, new_ip)

# 7. typicalDoorThickness
old_tdt = "${escapeHtml(s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}"
new_tdt = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.typicalDoorThicknessZh || s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness : s.engineeringMatrix.doorThicknessMatrix.typicalDoorThicknessEn || s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}"
if old_tdt in text:
    text = text.replace(old_tdt, new_tdt)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs remaining fields localized!")
