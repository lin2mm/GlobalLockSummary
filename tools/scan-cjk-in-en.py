# -*- coding: utf-8 -*-
import os
import re

cjk_pattern = re.compile(r'[\u4e00-\u9fff]+')
en_dir = '_site/en'

findings = []

for root, dirs, files in os.walk(en_dir):
    for f in files:
        if f.endswith('.html'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                lines = fp.readlines()
            for idx, line in enumerate(lines, 1):
                # 排除页面底部通用反馈邮箱或已知不可避免的特定字段（如果有的话）
                # 我们找出所有出现中文字符的行
                matches = cjk_pattern.findall(line)
                if matches:
                    findings.append({
                        'file': path,
                        'line_no': idx,
                        'matches': list(set(matches)),
                        'text': line.strip()[:140]
                    })

print(f"Total CJK occurrences found in _site/en: {len(findings)}")
by_file = {}
for item in findings:
    by_file.setdefault(item['file'], []).append(item)

for fpath, items in list(by_file.items())[:15]:
    print(f"\nFile: {fpath} ({len(items)} lines with CJK):")
    for it in items[:3]:
        print(f"  L{it['line_no']}: {it['matches']} => {it['text']}")
