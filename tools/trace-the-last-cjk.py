# -*- coding: utf-8 -*-
import subprocess

for f in ['euro-cylinder-mortise.html', 'in-mortise-rim.html', 'rim-nightlatch.html', 'sg-hdb-mortise.html', 'uk-5-lever-mortice.html', 'us-deadbolt.html']:
    p = f'_site/en/locks/{f}'
    out = subprocess.check_output(['python3', '-c', f"""
import re
with open('{p}', 'r', encoding='utf-8') as fp:
    lines = fp.readlines()
cjk = re.compile(r'[\u4e00-\u9fff]+')
for i, line in enumerate(lines, 1):
    m = cjk.findall(line)
    if m and m != ['中文']:
        print(f'{f} L{{i}}: {{m}} => {{line.strip()[:100]}}')
"""]).decode('utf-8')
    print(out)
