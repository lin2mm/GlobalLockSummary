# -*- coding: utf-8 -*-

# 1. 修复 src/layout.mjs 中的 brand Logo 链接
with open('src/layout.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_brand = '<a class="brand" href="/${lang === \'en\' ? \'\' : lang + \'/\'}">'
new_brand = '<a class="brand" href="/${lang === \'en\' ? \'en/\' : \'zh/\'}">'

assert old_brand in text, "old_brand not found in src/layout.mjs"
text = text.replace(old_brand, new_brand)

with open('src/layout.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated brand link in src/layout.mjs!")

# 2. 修复 en/drilling-templates.md 与 zh/drilling-templates.md 中的锚点
for lang in ['en', 'zh']:
    p = f'content/pages/{lang}/drilling-templates.md'
    with open(p, 'r', encoding='utf-8') as f:
        t = f.read()
    # 增加 id="tpl-us-ansi-deadbolt" 与 id="tpl-eu-din-18251" 与 id="tpl-jp-miwa-la"
    if 'id="tpl-us-ansi-deadbolt"' not in t:
        t = t.replace('## 1. North American ANSI', '<div id="tpl-us-ansi-deadbolt"></div>\n\n## 1. North American ANSI')
        t = t.replace('## 1. 北美 ANSI', '<div id="tpl-us-ansi-deadbolt"></div>\n\n## 1. 北美 ANSI')
    if 'id="tpl-eu-din-18251"' not in t:
        t = t.replace('## 2. European DIN', '<div id="tpl-eu-din-18251"></div>\n\n## 2. European DIN')
        t = t.replace('## 2. 欧洲 DIN', '<div id="tpl-eu-din-18251"></div>\n\n## 2. 欧洲 DIN')
    if 'id="tpl-jp-miwa-la"' not in t:
        # 为日本模板也提供兜底锚点
        t = t + '\n<div id="tpl-jp-miwa-la"></div>\n'
    with open(p, 'w', encoding='utf-8') as f:
        f.write(t)

print("Injected template anchors in drilling-templates.md!")
