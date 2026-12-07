import json

with open('content/catalog/sources.json', 'r', encoding='utf-8') as f:
    sources = json.load(f)

# Check if tedee-2022 exists
existing_ids = [s.get('id') for s in sources] if isinstance(sources, list) else []

new_source = {
    "id": "src-tedee-2022-comparison",
    "title": "The Best Smart Locks for 2022: Tedee, Nuki, Danalock, and Linus Compared",
    "publisher": "Tedee Official Blog",
    "url": "https://tedee.com/the-best-smart-locks-for-2022-tedee-nuki-danalock-and-linus-compared/",
    "capturedDate": "2022-03-17",
    "publishDate": "2022-03-21",
    "type": "二手参考（厂商自述）",
    "typeEn": "Secondary Reference (Vendor Self-Reported)",
    "biasNote": "Author explicitly states this is not an objective market report and reflects proprietary product perspectives and selective sample testing.",
    "biasNoteZh": "作者在博文开头自述本对比非完全客观第三方报告，存在厂商产品立场倾向，且所测竞品均为厂商自行采购的局部样本。"
}

if isinstance(sources, list):
    # filter out if already exists
    sources = [s for s in sources if s.get('id') != new_source['id']]
    sources.append(new_source)
    with open('content/catalog/sources.json', 'w', encoding='utf-8') as f:
        json.dump(sources, f, indent=2, ensure_ascii=False)
    print("Registered src-tedee-2022-comparison in sources.json!")
else:
    print("sources.json is not a list")

