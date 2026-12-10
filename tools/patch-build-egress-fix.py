# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_s = "${escapeHtml(s.engineeringMatrix.egressCompliance.standard)} (反向阻尼 ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.backdriveTorqueMaxZh || s.engineeringMatrix.egressCompliance.backdriveTorqueMax : s.engineeringMatrix.egressCompliance.backdriveTorqueMaxEn || s.engineeringMatrix.egressCompliance.backdriveTorqueMax)})"
new_s = "${escapeHtml(s.engineeringMatrix.egressCompliance.standard)} (${lang === 'zh' ? '反向阻尼: ' : 'Back-drive drag: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.backdriveTorqueMaxZh || s.engineeringMatrix.egressCompliance.backdriveTorqueMax : s.engineeringMatrix.egressCompliance.backdriveTorqueMaxEn || s.engineeringMatrix.egressCompliance.backdriveTorqueMax)})"

assert old_s in text, "old_s not found"
text = text.replace(old_s, new_s)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs egress backdrive localized!")
