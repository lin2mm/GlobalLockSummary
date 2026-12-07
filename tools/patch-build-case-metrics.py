# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 替换 keyMetrics 渲染
old_metrics = "const metricChips = (c.keyMetrics ? Object.entries(c.keyMetrics).map(([k, v]) => `${k} ${v}`) : []).join(' · ');"
new_metrics = """const metricChips = (c.keyMetrics ? Object.entries(c.keyMetrics).filter(([k]) => !k.endsWith('En') && !k.endsWith('Zh')).map(([k, v]) => {
        const val = lang === 'zh' ? v : (c.keyMetrics[`${k}En`] || v);
        return `${k} ${val}`;
      }) : []).join(' · ');"""

if old_metrics in text:
    text = text.replace(old_metrics, new_metrics)
    with open('build.mjs', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Updated metricChips in build.mjs!")
else:
    print("old_metrics not found in build.mjs")
