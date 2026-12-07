with open('content/site.json', 'r', encoding='utf-8') as f:
    text = f.read()

import json
data = json.loads(text)

# 确保 en 导航中的每个项都以 en/ 开头
for item in data['navigation']['en']:
    if not item['href'].startswith('en/'):
        item['href'] = 'en/' + item['href'].lstrip('/')

with open('content/site.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Updated content/site.json EN navigation hrefs to start with en/!")
