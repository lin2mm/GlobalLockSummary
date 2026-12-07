import glob
import re
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self, ignore_details=False):
        super().__init__()
        self.ignore_details = ignore_details
        self.details_depth = 0
        self.skip_depth = 0
        self.texts = []
        
    def handle_starttag(self, tag, attrs):
        if tag in ['script', 'style', 'noscript']:
            self.skip_depth += 1
        elif tag == 'details' and self.ignore_details:
            self.details_depth += 1
            
    def handle_endtag(self, tag):
        if tag in ['script', 'style', 'noscript']:
            self.skip_depth = max(0, self.skip_depth - 1)
        elif tag == 'details' and self.ignore_details:
            self.details_depth = max(0, self.details_depth - 1)
            
    def handle_data(self, data):
        if self.skip_depth == 0 and self.details_depth == 0:
            self.texts.append(data)
            
    def get_text(self):
        return ' '.join(self.texts)

# Key targets for U9
pages_to_check = [
    ("Home", "index.html"),
    ("Design Guide", "design-guide.html"),
    ("Dimension Ref", "dimension-reference.html"),
    ("Retrofit Index", "retrofit-index.html"),
    ("Competitors", "competitors.html"),
    ("Timeline", "competitors-timeline.html"),
    ("Competitor Subpage (Tedee PRO)", "competitors-tedee-pro.html"),
    ("Competitor Subpage (Nuki Ultra)", "competitors-nuki-smart-lock-ultra.html"),
    ("Reviews Index", "competitor-reviews.html"),
    ("Sources & Confidence", "sources-confidence.html"),
    ("Open Items", "open-items.html"),
    ("Data & Downloads", "data.html")
]

print("=== STATS AUDIT TABLE ===")
print("| Page Name | Lang | File Path | Total Words/Chars | Visible Words/Chars |")
print("| :--- | :--- | :--- | :--- | :--- |")

for name, rel in pages_to_check:
    for lang in ['zh', 'en']:
        path = f"_site/{lang}/{rel}" if rel != "index.html" else (f"_site/index.html" if lang == 'zh' else f"_site/en/index.html")
        try:
            with open(path, 'r', encoding='utf-8') as f:
                c = f.read()
            p1 = TextExtractor(ignore_details=False)
            p1.feed(c)
            t_tot = p1.get_text()
            
            p2 = TextExtractor(ignore_details=True)
            p2.feed(c)
            t_vis = p2.get_text()
            
            if lang == 'zh':
                tot = len(re.findall(r'[\u4e00-\u9fff]', t_tot))
                vis = len(re.findall(r'[\u4e00-\u9fff]', t_vis))
                unit = "字"
            else:
                tot = len(re.findall(r'\b[a-zA-Z0-9_\'-]+\b', t_tot))
                vis = len(re.findall(r'\b[a-zA-Z0-9_\'-]+\b', t_vis))
                unit = "words"
                
            print(f"| {name} | {lang.upper()} | `{path}` | {tot:,} {unit} | {vis:,} {unit} |")
        except Exception as e:
            print(f"| {name} | {lang.upper()} | `{path}` | Not available | Not available |")

