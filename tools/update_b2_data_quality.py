with open("content/pages/zh/data-quality.md", "r", encoding="utf-8") as f:
    zh = f.read()

zh = zh.replace("无外网核实时无法确认独立性", "尚未取得一手资料，无法确认独立性")
zh = zh.replace("经排查为原型代码残留 | 从三表前台逻辑中彻底剥离 | **已完成剥离**", "经排查为原型代码残留 | 移除前台显示，值设为“未获取” | **已完成剥离**")
zh = zh.replace("curl 测试阻断，无法验证一手出处", "尚未取得一手资料，无法确认一手出处")
zh = zh.replace("外网直连阻断或报 404/400", "尚未取得一手资料，存在死链与失效风险")
zh = zh.replace("物理量纲 $mA \times ms = \\mu C$", "物理量纲 mA × ms = μC")
zh = zh.replace("物理量纲 $mA \times ms = \\mu C$", "物理量纲 mA × ms = μC")

# Handle any raw tab characters in FIND-08 line
zh_lines = zh.splitlines()
new_zh_lines = []
for line in zh_lines:
    if "FIND-08" in line:
        line = '| **FIND-08** | 门框独立传感电量公式 (Q_day) | 毫安 (mA) 与毫秒 (ms) 乘积未除以 3,600,000 | 物理量纲 mA × ms = μC | 登记至 Backlog (TSK-01)，待阶段 4 专项实施 | **已登记待办** |'
    new_zh_lines.append(line)
zh = "\n".join(new_zh_lines) + "\n"

with open("content/pages/zh/data-quality.md", "w", encoding="utf-8") as f:
    f.write(zh)

with open("content/pages/en/data-quality.md", "r", encoding="utf-8") as f:
    en = f.read()

en = en.replace("Cannot verify independently offline", "Primary source data not yet obtained")
en = en.replace("Early prototype residue | Decouple from all front-facing tables | **Decoupled**", "Early prototype residue | Suppress frontend display and mark Unacquired | **Decoupled**")
en = en.replace("Outbound network blocked in sandbox", "Primary source data not yet obtained")
en = en.replace("Direct download blocked or failed", "Primary source data not yet obtained, deadlink risk")

en_lines = en.splitlines()
new_en_lines = []
for line in en_lines:
    if "FIND-08" in line:
        line = '| **FIND-08** | Frame module energy formula (Q_day) | Product of mA and ms not divided by 3,600,000 | Dimensional physics mA × ms = μC | Log into Backlog (TSK-01) for Stage 4 execution | **Logged Backlog** |'
    new_en_lines.append(line)
en = "\n".join(new_en_lines) + "\n"

with open("content/pages/en/data-quality.md", "w", encoding="utf-8") as f:
    f.write(en)

print("Updated data-quality.md for zh and en")
