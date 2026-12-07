# -*- coding: utf-8 -*-
import os
import re

cjk_pattern = re.compile(r'[\u4e00-\u9fff]+')
en_locks_dir = '_site/en/locks'

files_with_cjk = []

for f in os.listdir(en_locks_dir):
    if f.endswith('.html'):
        p = os.path.join(en_locks_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            content = fp.read()
        
        # 排除导航栏切换器中的 '中文'
        content_no_nav = re.sub(r'<a class="langswitch__link"[^>]*>中文</a>', '', content)
        matches = cjk_pattern.findall(content_no_nav)
        if matches:
            files_with_cjk.append((f, len(matches), list(set(matches))[:10]))

print(f"Total lock files with unexpected CJK: {len(files_with_cjk)}")
for f, count, samples in files_with_cjk[:10]:
    print(f"  {f}: {count} occurrences, e.g. {samples}")
