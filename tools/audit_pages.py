import os, re, glob
from html.parser import HTMLParser

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.in_title = False
        self.h1 = ""
        self.in_h1 = False
        self.h2_count = 0
        self.table_count = 0
        self.img_count = 0
        self.img_sources = []
        self.details_count = 0
        self.card_count = 0
        self.in_links = []
        self.out_links = []
        self.text_chunks = []
        self.current_tag = None
        self.table_cells = 0

    def handle_starttag(self, tag, attrs):
        self.current_tag = tag
        attr_dict = dict(attrs)
        classes = attr_dict.get('class', '').split()
        if tag == 'title':
            self.in_title = True
        elif tag == 'h1':
            self.in_h1 = True
        elif tag == 'h2':
            self.h2_count += 1
        elif tag == 'table':
            self.table_count += 1
        elif tag in ('td', 'th'):
            self.table_cells += 1
        elif tag == 'img':
            self.img_count += 1
            src = attr_dict.get('src')
            if src:
                self.img_sources.append(src)
        elif tag == 'details':
            self.details_count += 1
        elif tag == 'a' and 'href' in attr_dict:
            href = attr_dict['href']
            if href.startswith(('http://', 'https://')) and 'globallocksummary' not in href:
                self.out_links.append(href)
            else:
                self.in_links.append(href)
        
        if any('card' in c or 'tile' in c or 'item' in c for c in classes):
            self.card_count += 1

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.in_h1 = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        elif self.in_h1:
            self.h1 += data
        self.text_chunks.append(data)

pages = [
    ('zh/index.html', 'en/index.html', '首页 / Home'),
    ('zh/euro-locks-overview.html', 'en/euro-locks-overview.html', '欧洲总览 / Euro Overview'),
    ('zh/design-guide.html', 'en/design-guide.html', '设计要点 / Design Guide'),
    ('zh/euro-locks-catalog.html', 'en/euro-locks-catalog.html', '欧洲条目子页 / Euro Catalog'),
    ('zh/tedee-2022-smart-locks-compared.html', 'en/tedee-2022-smart-locks-compared.html', 'Tedee 子页 / Tedee Review'),
    ('zh/locks/nordic-oval-cylinder.html', 'en/locks/nordic-oval-cylinder.html', '北欧锁族 / Nordic Oval'),
    ('zh/locks/swiss-round-cylinder.html', 'en/locks/swiss-round-cylinder.html', '瑞士锁族 / Swiss RZ'),
    ('zh/measure.html', 'en/measure.html', '测量模板 / Measurement Guide')
]

results = []

for p_zh, p_en, label in pages:
    for lang, p in [('zh', p_zh), ('en', p_en)]:
        full_p = os.path.join('_site', p)
        if not os.path.exists(full_p):
            print(f'Missing: {full_p}')
            continue
        content = open(full_p, encoding='utf-8').read()
        parser = PageParser()
        parser.feed(content)
        
        full_text = " ".join("".join(parser.text_chunks).split())
        cjk_chars = len(re.findall(r'[\u4e00-\u9fff]', full_text))
        latin_words = len(re.findall(r'[a-zA-Z0-9_-]+', full_text))
        display_words = f"{cjk_chars} 字" if lang == 'zh' else f"{latin_words} words"
        
        # calculate image sizes
        img_total_kb = 0
        for isrc in parser.img_sources:
            clean_src = isrc.split('?')[0].lstrip('/')
            local_img = os.path.join('_site', clean_src)
            if os.path.exists(local_img):
                img_total_kb += os.path.getsize(local_img) / 1024
        
        fsize_kb = round(os.path.getsize(full_p) / 1024, 1)
        
        results.append({
            'lang': lang,
            'path': '/' + p.replace('.html', ''),
            'title': parser.title.strip(),
            'h1': parser.h1.strip(),
            'words': display_words,
            'h2': parser.h2_count,
            'tables': parser.table_count,
            'cells': parser.table_cells,
            'imgs': parser.img_count,
            'cards': parser.card_count,
            'in_links': len(parser.in_links),
            'out_links': len(parser.out_links),
            'details': parser.details_count,
            'fsize_kb': fsize_kb,
            'img_kb': round(img_total_kb, 1),
            'full_text': full_text
        })

print(f"Parsed {len(results)} pages successfully.")
for r in results:
    print(f"| {r['path']} | 200 | {r['title'][:20]} | {r['h1'][:20]} | {r['words']} | {r['h2']} | {r['tables']} | {r['imgs']} | {r['cards']} | {r['in_links']} | {r['out_links']} | {r['details']} | {r['fsize_kb']} | {r['img_kb']} |")
