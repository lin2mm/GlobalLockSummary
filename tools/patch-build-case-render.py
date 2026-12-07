# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 替换 installation cases 在 lockPage 中的展示
old_case_title = "${escapeHtml(c.id)} · ${escapeHtml(c.title)}"
new_case_title = "${escapeHtml(c.id)} · ${escapeHtml(lang === 'zh' ? c.titleZh || c.title : c.titleEn || c.title)}"
if old_case_title in text:
    text = text.replace(old_case_title, new_case_title)

old_case_desc = "<p>${escapeHtml(c.description)}</p>"
new_case_desc = "<p>${escapeHtml(lang === 'zh' ? c.descriptionZh || c.description : c.descriptionEn || c.description)}</p>"
if old_case_desc in text:
    text = text.replace(old_case_desc, new_case_desc)

old_case_check = '<p class="lock-detail-sample__check"><b>${escapeHtml(checkLabel)}：</b>${escapeHtml(c.physicalVerification)}</p>'
new_case_check = '<p class="lock-detail-sample__check"><b>${escapeHtml(checkLabel)}：</b>${escapeHtml(lang === \'zh\' ? c.physicalVerificationZh || c.physicalVerification : c.physicalVerificationEn || c.physicalVerification)}</p>'
if old_case_check in text:
    text = text.replace(old_case_check, new_case_check)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs case rendering with bilingual fields!")
