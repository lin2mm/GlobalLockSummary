# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 修复首页 pure portal 的 "基准: " 为根据语言动态显示
old_baseline_tag = '<span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">基准: </span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, \'\').trim())}'
new_baseline_tag = '<span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">${isZh ? \'基准: \' : \'Baseline: \'}</span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, \'\').trim())}'

assert old_baseline_tag in text, "old_baseline_tag not found in build.mjs"
text = text.replace(old_baseline_tag, new_baseline_tag)

# 2. 修复 build.mjs 中的硬编码中文标签：🔑 原厂钥匙胚槽型、❄️ 极限气候与电池衰减、🔄 执手回弹弹簧阻力
old_three_labels = """              <div><b>🔑 原厂钥匙胚槽型:</b> ${escapeHtml(s.engineeringMatrix.keywaySpecification || 'N/A')}</div>
              <div><b>❄️ 极限气候与电池衰减:</b> ${escapeHtml(s.engineeringMatrix.coldWeatherDerating || 'N/A')}</div>
              <div><b>🔄 执手回弹弹簧阻力:</b> ${escapeHtml(s.engineeringMatrix.handleSpringResistance || 'N/A')}</div>"""

new_three_labels = """              <div><b>🔑 ${lang === 'zh' ? '原厂钥匙胚槽型' : 'Keyway Specification'}:</b> ${escapeHtml(s.engineeringMatrix.keywaySpecification || 'N/A')}</div>
              <div><b>❄️ ${lang === 'zh' ? '极限气候与电池衰减' : 'Extreme Climate & Battery'}:</b> ${escapeHtml(s.engineeringMatrix.coldWeatherDerating || 'N/A')}</div>
              <div><b>🔄 ${lang === 'zh' ? '执手回弹弹簧阻力' : 'Handle Spring Resistance'}:</b> ${escapeHtml(s.engineeringMatrix.handleSpringResistance || 'N/A')}</div>"""

assert old_three_labels in text, "old_three_labels not found in build.mjs"
text = text.replace(old_three_labels, new_three_labels)

# 3. 修复 renderGalleryCard 中的默认占位符（如 "标配门厚"、"直驱减速"、"标准背距"）
old_card_tags = """        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⌖ ${escapeHtml(item.engineeringMatrix?.shearLineClearance ? item.engineeringMatrix.shearLineClearance.split('/')[0] : '标准背距')}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⎔ ${escapeHtml(item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || '标配门厚')}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⚡ ${escapeHtml(item.engineeringMatrix?.gearboxSpec ? item.engineeringMatrix.gearboxSpec.split('；')[0] : '直驱减速')}</span>"""

new_card_tags = """        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⌖ ${escapeHtml(item.engineeringMatrix?.shearLineClearance ? (lang === 'zh' ? item.engineeringMatrix.shearLineClearance.split('/')[0] : (item.engineeringMatrix.shearLineClearanceEn || item.engineeringMatrix.shearLineClearance).split('/')[0]) : (lang === 'zh' ? '标准背距' : 'Standard Backset'))}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⎔ ${escapeHtml(item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || (lang === 'zh' ? '标配门厚' : 'Door Thickness'))}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⚡ ${escapeHtml(item.engineeringMatrix?.gearboxSpec ? (lang === 'zh' ? item.engineeringMatrix.gearboxSpec.split('；')[0] : (item.engineeringMatrix.gearboxSpecEn || item.engineeringMatrix.gearboxSpec).split(';')[0]) : (lang === 'zh' ? '直驱减速' : 'Direct Reduction'))}</span>"""

assert old_card_tags in text, "old_card_tags not found in build.mjs"
text = text.replace(old_card_tags, new_card_tags)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs base tags localized successfully!")
