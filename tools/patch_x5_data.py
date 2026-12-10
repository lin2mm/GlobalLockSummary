import json

# 1. Tedee PRO 55mm
with open("content/catalog/competitors.json", "r", encoding="utf-8") as f:
    comps = json.load(f)

for c in comps:
    if c.get("id") == "tedee-pro":
        if "dimensions" in c:
            c["dimensions"]["depthNote"] = "测量边界：未获取"

with open("content/catalog/competitors.json", "w", encoding="utf-8") as f:
    json.dump(comps, f, indent=2, ensure_ascii=False)

# 2. Update retrofit-index.json "已核实" with no link to "待核"
with open("content/catalog/retrofit-index.json", "r", encoding="utf-8") as f:
    r_index = json.load(f)

count_changed = 0
def sanitize_nodes(node):
    global count_changed
    if isinstance(node, dict):
        if node.get("zh") == "已核实" and not node.get("sourceUrl"):
            node["zh"] = "待核"
            count_changed += 1
        for v in node.values():
            sanitize_nodes(v)
    elif isinstance(node, list):
        for item in node:
            sanitize_nodes(item)

sanitize_nodes(r_index)

with open("content/catalog/retrofit-index.json", "w", encoding="utf-8") as f:
    json.dump(r_index, f, indent=2, ensure_ascii=False)

print(f"Updated {count_changed} unlinked '已核实' to '待核' in retrofit-index.json.")
