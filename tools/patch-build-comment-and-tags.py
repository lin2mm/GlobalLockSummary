# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. 替换 HTML 注释中的中文
old_comment = "<!-- 极简五金公差微标签替代冗长文字 -->"
new_comment = "<!-- Hardware tolerance micro-chips -->"
text = text.replace(old_comment, new_comment)

# 2. 替换 typicalDoorThickness 在卡片上的渲染为双语
old_door_tag = "${escapeHtml(item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || (lang === 'zh' ? '标配门厚' : 'Door Thickness'))}"
new_door_tag = "${escapeHtml(lang === 'zh' ? item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThicknessZh || item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || '标配门厚' : item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThicknessEn || item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || 'Door Thickness')}"
text = text.replace(old_door_tag, new_door_tag)

# 3. 修复 install-gallery.html 中的中文锁型名 (lockFamilyName)
old_fam_span = "lockFamilyName"
# 我们检查 installGalleryBody 的实现
print("Done patching build.mjs tags!")

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)
