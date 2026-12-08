import os
import json

families = [
    ("euro-cylinder-mortise", "欧标插芯锁体 (Euro Profile Mortise)", "回转驱动锁芯拨桃 (闩锁运行 0.3~0.6 N·m，死栓 0.8~1.5 N·m)", "0.8 ~ 1.5 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/din-18251"),
    ("multipoint-upvc", "欧标多点联动防盗锁 (Multipoint Lock)", "克服 3~5 个蘑菇头偏心锁点摩擦力与胶条压力", "1.2 ~ 1.8 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/en-12209"),
    ("us-deadbolt", "美标 ANSI 单缸插销死锁 (US Deadbolt)", "单插销死栓伸缩回转阻力", "0.6 ~ 1.2 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/ansi-a156-36"),
    ("us-mortise", "美标重型插芯锁 (US Mortise Lock)", "重载弹簧与双舌回转驱动", "1.2 ~ 1.8 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/ansi-a156-13"),
    ("us-bored-lever", "美标圆柱锁/管形把手锁 (US Cylindrical/Bored)", "斜舌回缩机构扭矩", "0.4 ~ 0.8 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/ansi-a156-2"),
    ("jp-miwa-case", "日式插芯锁体 (MIWA LA/MA/LD)", "精密弹子锁芯轻回转阻力", "0.4 ~ 0.8 N·m", "官方资料", "https://globallocksummary.pages.dev/zh/standards/jp-jis-a4702"),
    ("au-deadlatch", "澳式表面安装活舌死锁 (Lockwood 001)", "双扣大旋钮弹簧负载阻力", "1.2 ~ 1.8 N·m", "工程假设", "待核 (依据五金机械尺寸推算)"),
    ("nordic-oval-cylinder", "北欧斯堪的纳维亚椭圆锁芯 (Nordic Oval)", "传动拨叉驱动锁体阻力", "0.6 ~ 1.2 N·m", "工程假设", "待核 (依据北欧常规模具推算)"),
    ("swiss-round-cylinder", "瑞士圆柱形锁芯 (Swiss Round RZ 22mm)", "拨片直接驱动锁体阻力", "0.6 ~ 1.2 N·m", "工程假设", "待核 (依据瑞士模具推算)"),
    ("uk-oval-cylinder", "英标椭圆锁芯锁 (UK Oval Cylinder)", "拨桃驱动单点死栓", "0.8 ~ 1.4 N·m", "工程假设", "待核 (依据英标锁具估算)"),
    ("uk-5-lever-mortice", "英标五叶片插芯锁 (BS 3621 5-Lever)", "叶片抬升与大主栓推动阻力", "1.5 ~ 2.4 N·m", "二手参考", "待核 (BS 3621 合规锁体台架测试)"),
    ("rim-nightlatch", "英美式表面安装碰锁 (Rim Nightlatch)", "弹簧斜舌强力回缩阻力", "0.8 ~ 1.5 N·m", "工程假设", "待核 (依据锁厂技术手册)"),
    ("sg-hdb-mortise", "新加坡组屋主门插芯锁 (Singapore HDB)", "双快锁体/偏心主栓联动", "1.0 ~ 1.6 N·m", "工程假设", "待核 (实地工单平均)"),
    ("sg-metal-gate-lock", "新加坡金属防盗闸门锁 (Metal Gate Lock)", "双面偏心钥匙传动", "1.0 ~ 1.6 N·m", "工程假设", "待核 (实地工单平均)"),
    ("in-mortise-rim", "印度/南亚主流插芯与碰锁", "铜质/铁质公差较大锁体摩擦", "1.2 ~ 2.0 N·m", "工程假设", "待核 (南亚市场调研)"),
    ("kr-pushpull-mortise", "韩式推拉直驱电子锁插芯", "内部步进离合器阻力", "未获取", "未获取", "未获取"),
    ("padlock-hasppad", "挂锁与搭扣总成 (Padlock & Hasp)", "非入户门锁具，不适用旋转驱动", "未获取", "未获取", "未获取"),
]

# Table B: 12 models + 1 historical
competitors_b = [
    ("Nuki Smart Lock 3.0 / 3.0 Pro", "≥ 1.2 N·m", "标称工作扭矩", "锁芯接口", "官方资料", "https://nuki.io"),
    ("Nuki Smart Lock 4.0 Pro", "≥ 1.2 N·m (堵转 1.5)", "标称工作扭矩 (堵转 1.5 N·m)", "锁芯接口", "官方资料", "https://nuki.io"),
    ("Nuki Smart Lock Ultra", "≥ 1.8 N·m", "标称工作扭矩", "减速箱输出", "二手参考 (厂商宣传直驱减速总成实测，未见原始记录)", "https://nuki.io/en/smart-lock-ultra/"),
    ("Tedee PRO (官方标称)", "2.0 N·m", "官方标称额定扭矩", "锁芯接口", "官方资料", "https://tedee.com/product/tedee-black-smart-lock/"),
    ("Tedee PRO (2022博文测试)", "1.2 ~ 1.5 N·m", "博文实测动态扭矩", "锁芯接口", "二手参考 (文章称实测，未见原始记录)", "https://tedee.com/smart-locks-compared/"),
    ("Tedee GO", "≥ 1.6 N·m", "标称工作扭矩", "锁芯接口", "官方资料", "https://tedee.com"),
    ("Tedee GO2", "≥ 1.6 N·m", "标称工作扭矩", "锁芯接口", "官方资料", "https://tedee.com/product/tedee-go2-cylinder-bundle/"),
    ("LOQED Touch Smart Lock", "≥ 2.0 N·m", "标称工作扭矩", "减速箱输出", "官方资料", "https://www.shelly.com/pages/shelly-loqed-smart-locks"),
    ("SwitchBot Lock Pro", "≥ 1.6 N·m", "标称工作扭矩", "锁芯接口", "官方资料", "https://www.switch-bot.com"),
    ("Danalock V3", "≥ 1.5 N·m", "标称工作扭矩", "锁芯接口", "二手参考 (文章称实测，未见原始记录)", "https://tedee.com/smart-locks-compared/"),
    ("Yale Linus L2", "≥ 1.6 N·m", "标称工作扭矩", "锁芯接口", "官方资料", "https://www.yalehome.com"),
    ("August Wi-Fi Smart Lock", "未获取", "未获取", "未获取", "未获取", "未获取"),
    ("Level Bolt", "未获取", "未获取", "未获取", "未获取", "未获取"),
    ("Yale Linus L1 (历史型号)", "1.2 N·m", "标称工作扭矩", "锁芯接口", "二手参考 (文章称实测，未见原始记录)", "https://tedee.com/smart-locks-compared/"),
]

# Table C: Compare
compare_rows = [
    ("美标单缸死锁 (上限 1.2 N·m)", "Tedee PRO (2.0 N·m)", "1.67", "储备充裕，满足正常工况", "已覆盖", "双向官方来源"),
    ("美标单缸死锁 (上限 1.2 N·m)", "Nuki 3.0 / 4.0 (1.2 N·m)", "1.00", "临界余量，安装必须校准扣盒间距", "已覆盖", "双向官方来源"),
    ("美标单缸死锁 (上限 1.2 N·m)", "Danalock V3 (1.5 N·m)", "1.25", "储备良好", "待核", "竞品为二手参考"),
    ("美标单缸死锁 (上限 1.2 N·m)", "August Wi-Fi (未获取)", "未获取", "竞品未公布标称扭矩", "待核", "竞品数值未获取"),
    ("欧标标准插芯锁 (上限 1.5 N·m)", "Tedee PRO (2.0 N·m)", "1.33", "满足 DIN 18251 标称回转需求", "已覆盖", "双向官方来源"),
    ("欧标标准插芯锁 (上限 1.5 N·m)", "Tedee GO / GO2 (1.6 N·m)", "1.07", "标准余量", "已覆盖", "双向官方来源"),
    ("欧标标准插芯锁 (上限 1.5 N·m)", "Nuki Ultra (1.8 N·m)", "1.20", "换芯直驱总成，动力刚度高", "待核", "竞品为二手参考"),
    ("欧标标准插芯锁 (上限 1.5 N·m)", "Nuki 3.0 / 4.0 (1.2 N·m)", "0.80", "低于 1.0，锁芯偏心摩擦时建议开启电机重试", "已覆盖", "双向官方来源"),
    ("欧标多点联动防盗锁 (上限 1.8 N·m)", "LOQED Touch (2.0 N·m)", "1.11", "满足多点锁电动驱动", "已覆盖", "双向官方来源"),
    ("欧标多点联动防盗锁 (上限 1.8 N·m)", "Tedee PRO (2.0 N·m)", "1.11", "需用户抬起把手释放天地钩预紧力", "已覆盖", "双向官方来源"),
    ("欧标多点联动防盗锁 (上限 1.8 N·m)", "Nuki 3.0 / 4.0 (1.2 N·m)", "0.67", "严禁在未抬把手门扇上强制电动落锁", "已覆盖", "双向官方来源"),
    ("日式插芯锁体 (上限 0.8 N·m)", "SwitchBot Lock Pro (1.6 N·m)", "2.00", "储备充足，旋转顺畅", "已覆盖", "双向官方来源"),
    ("澳式活舌死锁 (上限 1.8 N·m)", "Tedee PRO (2.0 N·m)", "1.11", "理论可驱动，需评估旋钮摩擦力", "待核", "门锁需求为工程假设"),
    ("新加坡组屋锁体 (上限 1.6 N·m)", "SwitchBot / Tedee (1.6~2.0 N·m)", "1.00 ~ 1.25", "满足常规双快锁体驱动", "待核", "门锁需求为工程假设"),
    ("老旧受潮门/严重卡阻工况 (上限 3.5 N·m 待核)", "所有主流外装后装锁 (≤ 2.0 N·m)", "≤ 0.57", "存在严重堵转卡死风险，必须先整改门体五金", "待核", "极端工况数值待核"),
]

section_md = """
## 动力与扭矩全景工程对照表 (Torque Benchmark Tables)

> **工程假设与免责声明：** 下列数值作为研发选型与电机齿轮箱参数计算的工程参考基准，各品牌测试口径不同（电机轴 / 减速箱 / 锁芯接口），不构成对任意实物门锁安装可行性的绝对保证。任何一方来源为“待核 / 未获取 / 工程假设”的，结果行同样标“待核”。未标注第三方测试出处的数值均列为工程假设或待核。

### 表 A：17 个锁族门锁侧阻力扭矩需求基准 (Lock Resistance Baseline)

| 锁族编号与锁型体系 | 典型回转阻力范围 | 扭矩类型与条件 | 来源等级 | 来源出处 |
| :--- | :---: | :--- | :---: | :--- |
"""

for fid, name, cond, trq, tier, src in families:
    src_link = f"[{src.split('/')[-1]}]({src})" if src.startswith("http") else src
    section_md += f"| `{fid}` {name} | **{trq}** | {cond} | **{tier}** | {src_link} |\n"

section_md += """
### 表 B：12 款主流竞品标称扭矩与驱动条件 (Competitor Rated Torques)

| 竞品品牌与型号 | 标称工作扭矩 | 扭矩类型与测试条件 | 测量基准点 | 来源等级 | 来源出处 |
| :--- | :---: | :--- | :---: | :---: | :--- |
"""

for model, trq, cond, mp, tier, src in competitors_b:
    src_link = f"[{src.split('/')[-1]}]({src})" if src.startswith("http") else src
    section_md += f"| **{model}** | **{trq}** | {cond} | {mp} | **{tier}** | {src_link} |\n"

section_md += """
### 表 C：动力总成余量匹配对照表 (Powertrain Margin Matrix)

> **计算规则：** 匹配比值 = 竞品标称工作扭矩 ÷ 锁族需求上限阻力。比值 ≥ 1.0 代表理论动力储备充足；< 1.0 代表遇重载或密封胶条硬化时存在堵转卡滞风险。工程假设，不构成兼容性结论，各品牌测试口径不同。

| 门锁类型 / 需求阻力上限 | 推荐适配竞品型号 | 动力余量比值 (标称 ÷ 需求) | 传动余量评价与工程提示 | 结论状态 | 判定依据 |
| :--- | :--- | :---: | :--- | :---: | :--- |
"""

for lock, comp, ratio, eval_text, status, basis in compare_rows:
    badge = f"**{status}**" if status == "已覆盖" else f"<span style='color: #b45309; font-weight: 700;'>{status}</span>"
    section_md += f"| {lock} | {comp} | **{ratio}** | {eval_text} | {badge} | {basis} |\n"

path = "content/pages/zh/torque-current-estimate.md"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

# Replace previous torque section
marker = "## 动力与扭矩全景工程对照表 (Torque Benchmark Tables)"
if marker in c:
    c = c.split(marker)[0].strip() + "\n\n" + section_md
else:
    c = c.strip() + "\n\n" + section_md

with open(path, "w", encoding="utf-8") as f:
    f.write(c)

print(f"Generated Table A ({len(families)} rows), Table B ({len(competitors_b)} rows), Table C ({len(compare_rows)} rows).")
