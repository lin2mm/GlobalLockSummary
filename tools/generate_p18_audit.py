import os, glob
from bs4 import BeautifulSoup

PAGES = [
    ('/', '_site/index.html', '/en/index.html'),
    ('设计要点页', '_site/zh/design-guide.html', '_site/en/design-guide.html'),
    ('尺寸速查页', '_site/zh/dimension-reference.html', '_site/en/dimension-reference.html'),
    ('改装设计索引页', '_site/zh/retrofit-index.html', '_site/en/retrofit-index.html'),
    ('来源与可信度页', '_site/zh/sources-confidence.html', '_site/en/sources-confidence.html'),
    ('状态感知页', '_site/zh/state-sensing.html', '_site/en/state-sensing.html'),
    ('门框模块页', '_site/zh/frame-module.html', '_site/en/frame-module.html'),
    ('驱动保护页', '_site/zh/drive-protection.html', '_site/en/drive-protection.html'),
    ('相邻产品页', '_site/zh/adjacent-products.html', '_site/en/adjacent-products.html'),
    ('待核清单页', '_site/zh/open-items.html', '_site/en/open-items.html'),
    ('数据与下载页', '_site/zh/data.html', '_site/en/data.html'),
    ('欧洲总览页', '_site/zh/euro-locks-overview.html', '_site/en/euro-locks-overview.html'),
    ('欧洲图谱页', '_site/zh/euro-locks-catalog.html', '_site/en/euro-locks-catalog.html'),
    ('测量页', '_site/zh/measure.html', '_site/en/measure.html'),
]

print("| 页面 | 语言 | HTTP | Title | H1 | 字数 | H2数 | 表格数 | 图片数 | 卡片数 | 内链数 | 外链数 | 折叠数 | 体积 (KB) |")
print("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")

for label, zh_path, en_path in PAGES:
    for lang, path in [('ZH', zh_path), ('EN', en_path)]:
        if not os.path.exists(path):
            print(f"| {label} | {lang} | 404 | 未获取 | 未获取 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |")
            continue
        size_kb = round(os.path.getsize(path) / 1024, 1)
        with open(path, 'r', encoding='utf-8') as fp:
            html = fp.read()
        soup = BeautifulSoup(html, 'html.parser')
        title = soup.title.string.strip() if soup.title and soup.title.string else 'None'
        h1 = soup.find('h1')
        h1_text = h1.get_text(strip=True)[:25] if h1 else 'None'
        text_len = len(soup.get_text(strip=True))
        h2_count = len(soup.find_all('h2'))
        table_count = len(soup.find_all('table'))
        img_count = len(soup.find_all('img'))
        card_count = len(soup.find_all(class_=lambda x: x and ('card' in x or 'tree-branch' in x)))
        details_count = len(soup.find_all('details'))
        
        links = soup.find_all('a')
        internal_links = [a for a in links if a.get('href') and not a.get('href').startswith('http')]
        external_links = [a for a in links if a.get('href') and a.get('href').startswith('http')]

        print(f"| {label} | {lang} | 200 | {title[:20]}... | {h1_text} | {text_len} | {h2_count} | {table_count} | {img_count} | {card_count} | {len(internal_links)} | {len(external_links)} | {details_count} | {size_kb} |")

