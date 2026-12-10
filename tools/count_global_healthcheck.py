import glob
import re

files = glob.glob('_site/**/*.html', recursive=True)
zh_files = [f for f in files if '/zh/' in f or f == '_site/index.html']
en_files = [f for f in files if '/en/' in f]

total_values = 0
sources_count = 0
pending_count = 0

for p in files:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    # Count tags
    total_values += c.count('官方资料') + c.count('二手参考') + c.count('工程假设') + c.count('未获取') + c.count('待核')
    sources_count += c.count('官方资料') + c.count('Official Documentation')
    pending_count += c.count('未获取') + c.count('待核') + c.count('Pending verification') + c.count('Not available')

print(f"Total HTML files generated: {len(files)}")
print(f"ZH pages: {len(zh_files)}, EN pages: {len(en_files)}")
print(f"Total tags found: {total_values}, Pending: {pending_count}")
