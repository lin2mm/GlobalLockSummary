# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_metrics_line = "⚙️ <b>${lang === 'zh' ? '实操指标:' : 'Metrics:'}</b> ${escapeHtml(fc.keyMetrics)}"
new_metrics_line = "⚙️ <b>${lang === 'zh' ? '实操指标:' : 'Metrics:'}</b> ${escapeHtml(lang === 'zh' ? fc.keyMetrics : (fc.keyMetricsEn || fc.keyMetrics))}"

assert old_metrics_line in text, "old_metrics_line not found"
text = text.replace(old_metrics_line, new_metrics_line)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs fieldCases metrics rendering!")
