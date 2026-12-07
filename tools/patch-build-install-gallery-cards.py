# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换 c.lockFamilyName 为根据语言动态显示
old_c_fam = '<a href="${lockLink}" style="color: #64748b; text-decoration: none; font-weight: 500;">${escapeHtml(c.lockFamilyName)}</a>'
new_c_fam = '<a href="${lockLink}" style="color: #64748b; text-decoration: none; font-weight: 500;">${escapeHtml(isZh ? c.lockFamilyNameZh || c.lockFamilyName : c.lockFamilyNameEn || c.lockFamilyName)}</a>'
assert old_c_fam in text, "old_c_fam not found"
text = text.replace(old_c_fam, new_c_fam)

# 2. 替换 metricChips 的数据源 (c.keyMetrics -> c.keyMetricsEn / c.keyMetricsZh)
old_mc_source = "const metricChips = (c.keyMetrics || '')"
new_mc_source = "const metricChips = ((isZh ? c.keyMetricsZh || c.keyMetrics : c.keyMetricsEn || c.keyMetrics) || '')"
assert old_mc_source in text, "old_mc_source not found"
text = text.replace(old_mc_source, new_mc_source)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs install-gallery cards localized!")
