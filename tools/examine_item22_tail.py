import json

with open('content/pages/zh/euro-locks-overview.md') as f:
    zh_text = f.read()

import re
cards = re.findall(r'<div class="euro-card".*?详情参数 →</a>\s*</div>\s*</div>\s*</div>', zh_text, re.DOTALL)
print("Found cards:", len(cards))
for idx, c in enumerate(cards):
    id_m = re.search(r'<span[^>]*font-family:\s*monospace;[^>]*>(.*?)</span>', c)
    title_m = re.search(r'<h4[^>]*>(.*?)</h4>', c)
    region_m = re.search(r'<b>所属地区:</b>\s*([^<]+)', c)
    img_m = re.search(r'<code>([^<]+)</code>', c)
    print(f"[{idx+1:02d}] ID={id_m.group(1) if id_m else 'None'} Region={region_m.group(1).strip() if region_m else 'None'} Img={img_m.group(1) if img_m else 'None'} Title={title_m.group(1) if title_m else 'None'}")
