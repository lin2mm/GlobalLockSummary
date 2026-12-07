# -*- coding: utf-8 -*-
import re

# 1. build.mjs: 默认 BASE_URL 设为 Cloudflare 域名
with open('build.mjs', 'r', encoding='utf-8') as f:
    build_mjs = f.read()

# 替换 BASE_URL
old_base = "const BASE_URL = process.env.SITE_URL || 'https://lin2mm.github.io/GlobalLockSummary';"
new_base = "const BASE_URL = process.env.SITE_URL || 'https://globallocksummary.pages.dev';"
assert old_base in build_mjs, "old_base not found in build.mjs"
build_mjs = build_mjs.replace(old_base, new_base)

# 隐藏各页面的 Edit on GitHub / Open on GitHub / Report error on GitHub record-link
old_record_link1 = '<p class="record-link"><a href="${escapeHtml(site.urls.repository)}/blob/main/content/catalog/lock-families/${escapeHtml(fam.id)}.json">${escapeHtml(t(terms.labels, \'openFile\', lang))}</a></p>'
build_mjs = build_mjs.replace(old_record_link1, '')

old_record_link2 = '<p class="record-link"><a href="${escapeHtml(site.urls.repository)}/issues">${escapeHtml(lang === \'zh\' ? \'指出错误或补充资料\' : \'Report an error or add a source\')}</a></p>'
build_mjs = build_mjs.replace(old_record_link2, '<p class="record-link"><a href="#feedback">${escapeHtml(lang === \'zh\' ? \'💬 向工程师反馈纠错或补充资料 →\' : \'💬 Report an error or add data →\')}</a></p>')

old_record_link3 = '<p class="record-link"><a href="${escapeHtml(site.urls.repository)}/blob/main/content/catalog/retrofit-architectures.json">${escapeHtml(t(terms.labels, \'openFile\', lang))}</a></p>'
build_mjs = build_mjs.replace(old_record_link3, '')

# llms.txt 中的源码仓库外链改为站内数据链接
old_llms_repo = '- [源码仓库](${site.urls.repository}): 数据文件每个锁族一个 JSON'
new_llms_repo = '- [锁型数据索引](/data/catalog.json): 数据文件每个锁族一个 JSON'
build_mjs = build_mjs.replace(old_llms_repo, new_llms_repo)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(build_mjs)
print("Updated build.mjs successfully!")

# 2. src/layout.mjs: 移除页脚的 "Source on GitHub" 链接
with open('src/layout.mjs', 'r', encoding='utf-8') as f:
    layout_mjs = f.read()

old_footer_gh = '<li><a href="${esc(site.urls.repository)}">${esc(site.footer.repository[lang] || \'Source on GitHub\')}</a></li>'
assert old_footer_gh in layout_mjs, "old_footer_gh not found in src/layout.mjs"
layout_mjs = layout_mjs.replace(old_footer_gh, '')

with open('src/layout.mjs', 'w', encoding='utf-8') as f:
    f.write(layout_mjs)
print("Updated src/layout.mjs successfully!")

# 3. content/pages/zh/identify.md & en/identify.md 中的 issues 链接改为 #feedback
with open('content/pages/zh/identify.md', 'r', encoding='utf-8') as f:
    zh_id = f.read()
zh_id = zh_id.replace('https://github.com/lin2mm/GlobalLockSummary/issues', '#feedback')
with open('content/pages/zh/identify.md', 'w', encoding='utf-8') as f:
    f.write(zh_id)

with open('content/pages/en/identify.md', 'r', encoding='utf-8') as f:
    en_id = f.read()
en_id = en_id.replace('https://github.com/lin2mm/GlobalLockSummary/issues', '#feedback')
with open('content/pages/en/identify.md', 'w', encoding='utf-8') as f:
    f.write(en_id)
print("Updated identify.md files successfully!")

# 4. content/catalog/standards.json 中的 issues 链接改为站内 #feedback
with open('content/catalog/standards.json', 'r', encoding='utf-8') as f:
    std = f.read()
std = std.replace('https://github.com/lin2mm/GlobalLockSummary/issues', '#feedback')
with open('content/catalog/standards.json', 'w', encoding='utf-8') as f:
    f.write(std)
print("Updated standards.json successfully!")
