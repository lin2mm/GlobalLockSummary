# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. statusText
old_st = "const statusText = item.status || 'R0';"
new_st = "const statusText = (lang === 'zh' ? item.statusZh || item.status : item.statusEn || item.status) || 'R0';"
if old_st in text:
    text = text.replace(old_st, new_st)

# 2. weatherstripSwellingTolerance
old_ws = "${escapeHtml(s.engineeringMatrix.weatherstripSwellingTolerance)}"
new_ws = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherstripSwellingToleranceZh || s.engineeringMatrix.weatherstripSwellingTolerance : s.engineeringMatrix.weatherstripSwellingToleranceEn || s.engineeringMatrix.weatherstripSwellingTolerance)}"
if old_ws in text:
    text = text.replace(old_ws, new_ws)

# 3. ratedMotorTorque
old_rmt = "${escapeHtml(s.engineeringMatrix.ratedMotorTorque)}"
new_rmt = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.ratedMotorTorqueZh || s.engineeringMatrix.ratedMotorTorque : s.engineeringMatrix.ratedMotorTorqueEn || s.engineeringMatrix.ratedMotorTorque)}"
if old_rmt in text:
    text = text.replace(old_rmt, new_rmt)

# 4. rentalOptimization.rating
old_ror = "${escapeHtml(s.engineeringMatrix.rentalOptimization.rating)}"
new_ror = "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.ratingZh || s.engineeringMatrix.rentalOptimization.rating : s.engineeringMatrix.rentalOptimization.ratingEn || s.engineeringMatrix.rentalOptimization.rating)}"
if old_ror in text:
    text = text.replace(old_ror, new_ror)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs euro remaining fields updated!")
