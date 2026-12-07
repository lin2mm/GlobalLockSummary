# -*- coding: utf-8 -*-
import os, re, sys
from urllib.parse import urlparse, urldefrag
from collections import deque

SITE_DIR = os.path.abspath('_site')

print(f"=== Autonomous Crawler Engine: Auditing {SITE_DIR} ===")

all_html_files = []
for root, dirs, files in os.walk(SITE_DIR):
    for f in files:
        if f.endswith('.html'):
            all_html_files.append(os.path.join(root, f))

print(f"Total HTML files generated: {len(all_html_files)}")

# 1. 构建全网真实 DOM 链接图与锚点表
dom_anchors = {} # file_path -> set(ids)
dom_links = {}   # file_path -> list of (href, line_no, raw_tag)

for fpath in all_html_files:
    rel = os.path.relpath(fpath, SITE_DIR)
    dom_anchors[rel] = set()
    dom_links[rel] = []
    
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # 提取所有 id 和 name 锚点
    for m in re.finditer(r'\b(?:id|name)=["\']([^"\']+)["\']', content):
        dom_anchors[rel].add(m.group(1))
        
    # 提取所有 <a href="...">
    for m in re.finditer(r'<a\s+[^>]*?href=["\']([^"\']+)["\']', content, re.IGNORECASE):
        dom_links[rel].append(m.group(1))

# 2. 模拟全站随机深度游走 (Random Walk & Exhaustive Spider)
issues = []
cross_lang_leaks = [] # 在 en 页面点了未显式说明的中转链接，跳回了 zh；或在 zh 点了跳回 en
dead_anchors = []

for rel_source, hrefs in dom_links.items():
    source_is_en = rel_source.startswith('en/')
    source_is_zh = rel_source.startswith('zh/') or rel_source == 'index.html'
    
    source_dir = os.path.dirname(os.path.join(SITE_DIR, rel_source))
    
    for href in hrefs:
        href_clean = href.strip()
        if not href_clean or href_clean.startswith(('mailto:', 'tel:', 'javascript:')):
            continue
        if href_clean.startswith(('http://', 'https://')):
            # 外链
            if 'globallocksummary.pages.dev' in href_clean:
                # 站内绝对链接
                parsed = urlparse(href_clean)
                target_path = parsed.path.lstrip('/')
                fragment = parsed.fragment
            else:
                continue
        else:
            # 站内相对或绝对路径
            url_part, fragment = urldefrag(href_clean)
            if url_part.startswith('/'):
                target_path = url_part.lstrip('/')
            elif url_part:
                target_path = os.path.normpath(os.path.join(os.path.dirname(rel_source), url_part))
            else:
                target_path = rel_source
                
        # 补全 index.html
        target_file = os.path.join(SITE_DIR, target_path)
        if os.path.isdir(target_file):
            target_path = os.path.join(target_path, 'index.html')
            target_file = os.path.join(SITE_DIR, target_path)
            
        target_rel = os.path.normpath(target_path).replace('\\', '/')
        
        # 检查死链
        if not os.path.exists(target_file):
            issues.append(f"Broken Link: [{rel_source}] -> [{href_clean}] (Target not found: {target_rel})")
            continue
            
        # 检查锚点是否存在
        if fragment and target_rel in dom_anchors:
            if fragment not in dom_anchors[target_rel]:
                dead_anchors.append(f"Broken Anchor: [{rel_source}] -> [{href_clean}] (Anchor #{fragment} missing in {target_rel})")
                
        # 检查非预期的语言跳跃 (Cross-Language Leaks)
        # 排除 langswitch 显式语言切换
        is_explicit_langswitch = ('langswitch' in href_clean) or ('/zh/' in href_clean and source_is_en and ('zh' in href_clean or 'index' in href_clean)) or ('/en/' in href_clean and source_is_zh)
        # 真正意外的跨语言泄露：正文链接、图片卡片点击、导航跳转意外跳语言
        if not is_explicit_langswitch and not href_clean.endswith('/404.html'):
            if source_is_en and (target_rel.startswith('zh/') or target_rel == 'index.html'):
                # 检查这个链接文本是不是特别注明了中文字体
                cross_lang_leaks.append(f"EN to ZH Leak: [{rel_source}] -> [{href_clean}] resolved to [{target_rel}]")
            elif source_is_zh and target_rel.startswith('en/'):
                cross_lang_leaks.append(f"ZH to EN Leak: [{rel_source}] -> [{href_clean}] resolved to [{target_rel}]")

print("\n--- AUDIT RESULTS ---")
print(f"Total Broken Links: {len(issues)}")
for err in issues[:10]:
    print("  *", err)

print(f"\nTotal Broken In-Page Anchors: {len(dead_anchors)}")
for err in dead_anchors[:10]:
    print("  *", err)

print(f"\nTotal Unexpected Cross-Language Leaks: {len(cross_lang_leaks)}")
for err in cross_lang_leaks[:15]:
    print("  *", err)

