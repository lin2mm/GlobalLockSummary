# -*- coding: utf-8 -*-

# au-deadlatch.json: 澳大利亚锁具标准官方引用
with open('content/catalog/lock-families/au-deadlatch.json', 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('"#feedback"', '"https://www.standards.org.au"')
with open('content/catalog/lock-families/au-deadlatch.json', 'w', encoding='utf-8') as f:
    f.write(text)

# jp-miwa-case.json: 日本 JIS 标准引用
with open('content/catalog/lock-families/jp-miwa-case.json', 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('"#feedback"', '"https://www.jisc.go.jp"')
with open('content/catalog/lock-families/jp-miwa-case.json', 'w', encoding='utf-8') as f:
    f.write(text)

# padlock-hasppad.json: 挂锁标准 CEN / ASTM 引用
with open('content/catalog/lock-families/padlock-hasppad.json', 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('"#feedback"', '"https://www.astm.org"')
with open('content/catalog/lock-families/padlock-hasppad.json', 'w', encoding='utf-8') as f:
    f.write(text)

# standards.json 中的 3 处
with open('content/catalog/standards.json', 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('"#feedback"', '"https://www.standards.org.au"')
with open('content/catalog/standards.json', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed valid official standards URLs!")
