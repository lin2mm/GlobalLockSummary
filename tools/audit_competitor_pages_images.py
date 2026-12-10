import os
import glob
import re

competitor_pages = [
    ("总览页 (Overview)", "zh/competitors.html"),
    ("总览页 (Overview En)", "en/competitors.html"),
    ("August Wi-Fi", "zh/competitors-august-wifi.html"),
    ("Danalock V3", "zh/competitors-danalock-v3.html"),
    ("Level Bolt", "zh/competitors-level-bolt.html"),
    ("LOQED Touch", "zh/competitors-loqed-touch.html"),
    ("Nuki 3.0", "zh/competitors-nuki-3.html"),
    ("Nuki 4.0 Pro", "zh/competitors-nuki-4-pro.html"),
    ("Nuki Smart Lock Ultra", "zh/competitors-nuki-smart-lock-ultra.html"),
    ("SwitchBot Lock Pro", "zh/competitors-switchbot-lock-pro.html"),
    ("Tedee GO", "zh/competitors-tedee-go.html"),
    ("Tedee GO2", "zh/competitors-tedee-go2.html"),
    ("Tedee PRO", "zh/competitors-tedee-pro.html"),
    ("Yale Linus L2", "zh/competitors-yale-linus-l2.html"),
]

print("=== Competitors Photos Reference Audit ===")
print("| 页面名称 | 页面路径 | competitors/photos/ 引用数 | 实物图部署状态 | 缺图说明 / 标注 |")
print("| :--- | :--- | :---: | :---: | :--- |")

for name, rel_path in competitor_pages:
    full_p = os.path.join("_site", rel_path)
    count = 0
    if os.path.exists(full_p):
        with open(full_p, "r", encoding="utf-8") as f:
            c = f.read()
            matches = re.findall(r'competitors/photos/[^"\'\s>]+', c)
            count = len(matches)
    
    status = "已引用" if count > 0 else "引用为 0"
    note = "正常渲染"
    if "nuki-3" in rel_path and "pro" not in rel_path:
        note = "暂无实物图 (维持矢量示意)"
    elif "nuki-4-pro" in rel_path:
        note = "暂无实物图 (维持矢量示意)"
    elif "tedee-go.html" in rel_path:
        note = "暂无实物图 (维持矢量示意)"
    elif count > 0:
        note = "真实实物图渲染"

    print(f"| {name} | `{rel_path}` | {count} | {status} | {note} |")
