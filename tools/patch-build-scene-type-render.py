# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_st_line = "${escapeHtml(fc.id)} · ${escapeHtml(fc.sceneType)}"
new_st_line = "${escapeHtml(fc.id)} · ${escapeHtml(lang === 'zh' ? fc.sceneTypeZh || fc.sceneType : fc.sceneTypeEn || fc.sceneType)}"

assert old_st_line in text, "old_st_line not found"
text = text.replace(old_st_line, new_st_line)

# 另外，修复反向阻尼在 egressCompliance 中的硬编码
old_egress_line = "${escapeHtml(s.engineeringMatrix.egressCompliance.standard)} (反向阻尼 ${escapeHtml(s.engineeringMatrix.egressCompliance.backdriveTorqueMax)})"
new_egress_line = "${escapeHtml(s.engineeringMatrix.egressCompliance.standard)} (${lang === 'zh' ? '反向阻尼' : 'Back-drive drag'} ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.backdriveTorqueMaxZh || s.engineeringMatrix.egressCompliance.backdriveTorqueMax : s.engineeringMatrix.egressCompliance.backdriveTorqueMaxEn || s.engineeringMatrix.egressCompliance.backdriveTorqueMax)})"

if old_egress_line in text:
    text = text.replace(old_egress_line, new_egress_line)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs sceneType and egress lines!")
