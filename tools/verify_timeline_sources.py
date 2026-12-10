import json

with open("content/catalog/timeline.json") as f:
    data = json.load(f)

print(f"Total timeline items: {len(data)}")
for i, item in enumerate(data):
    brand = item.get("brand")
    model = item.get("model")
    release = item.get("release")
    source_name = item.get("source_name")
    source_url = item.get("source_url")
    print(f"[{i+1}] {brand} {model} ({release}) -> {source_name}: {source_url}")
