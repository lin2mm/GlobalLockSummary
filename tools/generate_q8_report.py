import json, os, re

PAGES = [
    ("首页", "_site/index.html", "_site/en/index.html"),
    ("设计要点页", "_site/zh/design-guide.html", "_site/en/design-guide.html"),
    ("尺寸速查页", "_site/zh/dimension-reference.html", "_site/en/dimension-reference.html"),
    ("改装设计索引页", "_site/zh/retrofit-index.html", "_site/en/retrofit-index.html"),
    ("竞品对比总览页", "_site/zh/competitors.html", "_site/en/competitors.html"),
    ("竞品子页 (Nuki)", "_site/zh/competitors-nuki-smart-lock-ultra.html", "_site/en/competitors-nuki-smart-lock-ultra.html"),
    ("来源与可信度页", "_site/zh/sources-confidence.html", "_site/en/sources-confidence.html"),
    ("状态感知页", "_site/zh/state-sensing.html", "_site/en/state-sensing.html"),
    ("门框模块页", "_site/zh/frame-module.html", "_site/en/frame-module.html"),
    ("驱动保护页", "_site/zh/drive-protection.html", "_site/en/drive-protection.html"),
    ("相邻产品页", "_site/zh/adjacent-products.html", "_site/en/adjacent-products.html"),
    ("待核清单页", "_site/zh/open-items.html", "_site/en/open-items.html"),
    ("数据与下载页", "_site/zh/data.html", "_site/en/data.html"),
    ("欧洲总览页", "_site/zh/euro-locks-overview.html", "_site/en/euro-locks-overview.html"),
    ("欧洲图谱页", "_site/zh/euro-locks-catalog.html", "_site/en/euro-locks-catalog.html"),
    ("测量页", "_site/zh/measure.html", "_site/en/measure.html"),
]

print("| 页面 | 语种 | HTTP | Title 摘要 | H1 标题 | 正文字数 | H2数 | 表格数 | 图数 | 内链 | 外链 | 折叠 | 体积 (KB) |")
print("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")

for name, zh_p, en_p in PAGES:
    for lang, p in [('ZH', zh_p), ('EN', en_p)]:
        if not os.path.exists(p):
            print(f"| {name} | {lang} | 404 | 未获取 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |")
            continue
        size_kb = round(os.path.getsize(p) / 1024, 1)
        with open(p, 'r', encoding='utf-8') as fp:
            html = fp.read()
        
        t_m = re.search(r'<title>([\s\S]*?)</title>', html)
        title = t_m.group(1).replace('\n', ' ').strip()[:20] if t_m else 'None'
        
        h1_m = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', html)
        h1 = re.sub(r'<[^>]+>', '', h1_m.group(1)).replace('\n', ' ').strip()[:20] if h1_m else 'None'
        
        plain = re.sub(r'<[^>]+>', ' ', html)
        words = len(re.sub(r'\s+', ' ', plain).strip())
        
        h2_count = len(re.findall(r'<h2', html, re.I))
        table_count = len(re.findall(r'<table', html, re.I))
        img_count = len(re.findall(r'<img|<svg', html, re.I))
        details_count = len(re.findall(r'<details', html, re.I))
        
        links = re.findall(r'href="([^"]*)"', html)
        int_c = sum(1 for l in links if not l.startswith('http') and not l.startswith('#'))
        ext_c = sum(1 for l in links if l.startswith('http'))
        
        print(f"| {name} | {lang} | 200 | {title}... | {h1}... | {words} | {h2_count} | {table_count} | {img_count} | {int_c} | {ext_c} | {details_count} | {size_kb} |")

