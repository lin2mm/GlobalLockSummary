import re

for lang in ['zh', 'en']:
    p = f'content/pages/{lang}/bestseller-matrix.md'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()

    # Update H1 and Title
    if lang == 'zh':
        c = c.replace('title: "海外电商爆款防盗机械锁兼容性排行榜"', 'title: "海外电商代表性防盗机械锁兼容性条目统计"')
        c = c.replace('# 🛒 海外电商爆款防盗机械锁兼容性排行榜', '# 📊 海外电商代表性防盗机械锁兼容性条目统计 (本库收录)')
        c = c.replace('## 1. 跨境电商畅销锁改装兼容总览', '## 1. 电商代表性机械锁改装兼容条目总览')
        c = re.sub(r'北美 #\d+：', '北美代表性型号：', c)
        c = re.sub(r'欧洲 #\d+：', '欧洲代表性型号：', c)
        c = re.sub(r'日本 #\d+：', '日本代表性型号：', c)
        c = re.sub(r'英国 #\d+：', '英国代表性型号：', c)
        c = c.replace('严禁', '应避免')
        c = c.replace('绝不', '不')
    else:
        c = c.replace('title: "Overseas E-Commerce Bestselling Mechanical Locks Matrix"', 'title: "Overseas E-Commerce Representative Locks Compatibility Catalog"')
        c = c.replace('# 🛒 Overseas E-Commerce Bestselling Mechanical Locks Matrix', '# 📊 Overseas E-Commerce Representative Locks Compatibility Catalog')
        c = c.replace('## 1. Cross-Border Bestseller Retrofit Overview', '## 1. Representative Mechanical Locks Retrofit Overview')
        c = re.sub(r'US #\d+:', 'US Representative Model:', c)
        c = re.sub(r'EU #\d+:', 'EU Representative Model:', c)
        c = re.sub(r'Japan #\d+:', 'Japan Representative Model:', c)
        c = re.sub(r'UK #\d+:', 'UK Representative Model:', c)

    with open(p, 'w', encoding='utf-8') as f:
        f.write(c)
    print(f"Patched {p}")

