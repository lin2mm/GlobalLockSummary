with open('content/pages/zh/field-issues.md') as f:
    zh = f.read()
with open('content/pages/en/field-issues.md') as f:
    en = f.read()

zh_target = '## 🛠 门框扣板 2mm 倒角工规规程 (Strike Plate Chamfering Engineering Spec)'
zh_repl = '<div id="strike-chamfer"></div>\n\n## 🛠 门框扣板 2mm 倒角工规规程 (Strike Plate Chamfering Engineering Spec)'

en_target = '## 🛠 Strike Plate Chamfering Engineering Spec (Eliminating 65% of Motor Stalls)'
en_repl = '<div id="strike-chamfer"></div>\n\n## 🛠 Strike Plate Chamfering Engineering Spec (Eliminating 65% of Motor Stalls)'

if zh_target in zh:
    zh = zh.replace(zh_target, zh_repl, 1)
    with open('content/pages/zh/field-issues.md', 'w') as f:
        f.write(zh)
    print("Patched zh/field-issues.md")

if en_target in en:
    en = en.replace(en_target, en_repl, 1)
    with open('content/pages/en/field-issues.md', 'w') as f:
        f.write(en)
    print("Patched en/field-issues.md")

