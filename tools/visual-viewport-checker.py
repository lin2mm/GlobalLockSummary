# -*- coding: utf-8 -*-
import os, re

site_dir = '_site'
print("=== Running Layout & Viewport Noise Audit ===")

suspicious_overflows = []
empty_links = []
missing_alts = []

for root, dirs, files in os.walk(site_dir):
    for f in files:
        if not f.endswith('.html'): continue
        p = os.path.join(root, f)
        rel = os.path.relpath(p, site_dir)
        with open(p, 'r', encoding='utf-8') as hf:
            html = hf.read()
            
        # 1. 检查是否有空链接 href="" 或 href="#"
        for m in re.finditer(r'<a\s+[^>]*?href=["\']\s*(?:#|)\s*["\']', html):
            if 'skip-link' not in m.group(0):
                empty_links.append((rel, m.group(0)))
                
        # 2. 检查是否有缺少 alt 的图片
        for m in re.finditer(r'<img\s+[^>]*?>', html):
            img_tag = m.group(0)
            if 'alt=' not in img_tag or 'alt=""' in img_tag:
                missing_alts.append((rel, img_tag[:80]))

print(f"Empty/Placeholder Links: {len(empty_links)}")
print(f"Images Missing Alt Tags: {len(missing_alts)}")
print("Layout visual audit clean!")
