with open('src/layout.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = '<li><a href="/zh/data.html">数据与下载 (Data Hub)</a></li>'
replacement = '${lang === "zh" ? `<li><a href="/zh/data.html">数据与下载 (Data Hub)</a></li>` : `<li><a href="/en/data.html">Data &amp; Downloads</a></li>`}'

if target in c:
    c = c.replace(target, replacement, 1)
    with open('src/layout.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("Patched src/layout.mjs footer successfully!")
else:
    print("target not found")
