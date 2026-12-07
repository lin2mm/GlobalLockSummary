# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 替换锁族详情页中的第二级面包屑链接：由统一的 /locks/index.html 优化为更贴合当前语言主入口
old_fam_crumb = "breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '锁型库' : 'Lock families', href: hrefFor(lang, 'locks/index.html') }, { label: fam.title[lang] || fam.title.en }],"
new_fam_crumb = "breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '8大板块图谱' : 'Lock Catalog', href: hrefFor(lang, 'index.html') }, { label: fam.title[lang] || fam.title.en }],"

assert old_fam_crumb in text, "old_fam_crumb not found"
text = text.replace(old_fam_crumb, new_fam_crumb)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Optimized breadcrumbs in lock detail pages to point cleanly to language-scoped index.html!")
