# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换 renderGalleryCard 中的 searchText 搜索词与 region
old_search_text = "const searchText = `${item.id} ${title} ${regionLabel} ${item.features || ''}`.toLowerCase();"
new_search_text = "const searchText = `${item.id} ${title} ${regionLabel} ${lang === 'zh' ? item.features || '' : (item.featuresEn || item.features || '')}`.toLowerCase();"
if old_search_text in text:
    text = text.replace(old_search_text, new_search_text)

# 2. 替换 regionLabel 在英文分类页中的中文
old_reg_label = "const regionLabel = item.region || '';"
new_reg_label = "const regionLabel = (lang === 'zh' ? item.regionZh || item.region : item.regionEn || item.region) || '';"
if old_reg_label in text:
    text = text.replace(old_reg_label, new_reg_label)

# 3. 替换 install-gallery.html 中的模板
old_ig_chip = """<span style="display: inline-block; background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600;">
                  ⚙️ ${escapeHtml(item.keyMetrics)}
                </span>"""
new_ig_chip = """<span style="display: inline-block; background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600;">
                  ⚙️ ${escapeHtml(lang === 'zh' ? item.keyMetrics : (item.keyMetricsEn || item.keyMetrics))}
                </span>"""
if old_ig_chip in text:
    text = text.replace(old_ig_chip, new_ig_chip)

# 4. 替换 install-gallery 中的锁族名链接
old_fam_name = "${escapeHtml(item.lockFamilyName)}"
new_fam_name = "${escapeHtml(lang === 'zh' ? item.lockFamilyNameZh || item.lockFamilyName : item.lockFamilyNameEn || item.lockFamilyName)}"
if old_fam_name in text:
    text = text.replace(old_fam_name, new_fam_name)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs gallery card & install gallery language switches!")
