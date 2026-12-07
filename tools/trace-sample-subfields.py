# -*- coding: utf-8 -*-
with open('_site/en/locks/jp-miwa-case.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.finditer(r'高弹性抗霉菌阻燃硅橡胶密封垫', text)
for m in matches:
    idx = m.start()
    print(text[max(0, idx-100):min(len(text), idx+150)])
    print('='*50)
