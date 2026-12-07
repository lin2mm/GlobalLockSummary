import re
from bs4 import BeautifulSoup

# We can parse with standard re or simple string splitting
pages = [
    ("zh/design-guide.html", "content/pages/zh/design-guide.md"),
    ("en/design-guide.html", "content/pages/en/design-guide.md"),
    ("zh/dimension-reference.html", "content/pages/zh/dimension-reference.md"),
    ("en/dimension-reference.html", "content/pages/en/dimension-reference.md"),
    ("zh/competitors.html", "content/pages/zh/competitors.md"),
    ("en/competitors.html", "content/pages/en/competitors.md"),
]

for label, p in pages:
    with open(p, 'r', encoding='utf-8') as fp:
        raw = fp.read()
    
    # Strip frontmatter
    if raw.startswith('---'):
        parts = raw.split('---', 2)
        if len(parts) >= 3:
            raw = parts[2]
            
    # Full text (HTML tags stripped)
    full_plain = re.sub(r'<[^>]+>', ' ', raw)
    full_clean = re.sub(r'\s+', ' ', full_plain).strip()
    
    # Visible text (strip <details>...</details>)
    visible_raw = re.sub(r'<details[\s\S]*?</details>', ' ', raw)
    visible_plain = re.sub(r'<[^>]+>', ' ', visible_raw)
    visible_clean = re.sub(r'\s+', ' ', visible_plain).strip()
    
    if label.startswith('zh/'):
        full_cnt = len(re.findall(r'[\u4e00-\u9fa5]', full_clean))
        vis_cnt = len(re.findall(r'[\u4e00-\u9fa5]', visible_clean))
        print(f"[{label}] 中文字符数: 全部={full_cnt}, 默认可见={vis_cnt}")
    else:
        full_cnt = len(full_clean.split())
        vis_cnt = len(visible_clean.split())
        print(f"[{label}] 英文单词数: 全部={full_cnt}, 默认可见={vis_cnt}")
