import json

# Update reviews_audit.json: mark all unverified / unacquired reviews as "未核对" and remove specific digits
with open("content/catalog/reviews_audit.json", "r", encoding="utf-8") as f:
    reviews = json.load(f)

for r in reviews:
    r["fetch_status"] = "未核对 (沙箱外部网络限制)"
    # Strip unverified lab numbers
    if "150ms" in r["summary_zh"]:
        r["summary_zh"] = r["summary_zh"].replace("150ms 左右", "明显缩短的通信延迟")
    if "45 dB" in r.get("key_findings", ""):
        r["key_findings"] = r.get("key_findings", "").replace("低于 45 dB", "低噪音运转")

with open("content/catalog/reviews_audit.json", "w", encoding="utf-8") as f:
    json.dump(reviews, f, indent=2, ensure_ascii=False)

print("Updated reviews_audit.json with 未核对 status and removed unverified digits")
