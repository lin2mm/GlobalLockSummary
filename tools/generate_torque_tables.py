import json

torque_section = """
## 动力与扭矩全景工程对照表 (Torque Benchmark Tables)

> **工程假设说明：** 下列数值作为研发选型与电机齿轮箱参数计算的工程参考基准，不构成对任意实物门锁安装可行性的绝对保证。未标注第三方测试出处的数值均列为工程假设或待核。

### 表 A：门锁侧阻力扭矩需求 (Lock Resistance Baseline)

| 锁族编号与代表锁型 | 开启/回转阻力范围 (N·m) | 典型工况与阻力条件 | 来源等级 | 来源出处 |
| :--- | :---: | :--- | :---: | :--- |
| `euro-cylinder-mortise` 欧标插芯锁体 | 0.8 ~ 1.5 N·m | 正常单锁点插销回转阻力 | **官方资料** | [DIN 18251 标准规范](/zh/standards/din-18251) |
| `euro-multipoint` 欧标多点联动防盗锁 | 1.8 ~ 2.5 N·m | 克服 3~5 个蘑菇头偏心锁点摩擦力与胶条弹性反弹力 | **工程假设** | 待核 (见多点锁现场避坑实录) |
| `us-deadbolt` 美标 ANSI 单缸插销死锁 | 0.6 ~ 1.2 N·m | 门扇无下沉正常对准工况 | **官方资料** | [ANSI/BHMA A156.36](/zh/standards/ansi-bhma-a156-36) |
| `us-deadbolt-misaligned` 美标插销卡阻工况 | 1.5 ~ 2.2 N·m | 门扇下沉 ±2.5mm 引发扣盒剪切摩擦卡死 | **二手参考** | 行业台架评测综合报告 |
| `au-deadlatch` 澳式表面安装活舌死锁 | 1.2 ~ 1.8 N·m | Lockwood 001 弹簧双扣大旋钮阻力 | **工程假设** | 待核 (五金实操手册估算) |
| `jp-miwa-case` 日式插芯锁体 (MIWA LA/MA) | 0.4 ~ 0.8 N·m | 日式精工精密弹子锁芯轻回转阻力 | **官方资料** | [JIS A 1510 规范](/zh/standards/jis-a-1510) |
| `sg-metal-gate-lock` 新加坡 HDB 金属防盗闸锁 | 1.0 ~ 1.6 N·m | 双面钥匙驱动偏心拨块机构 | **工程假设** | 待核 (现场工单汇总) |

### 表 B：竞品标称扭矩与供电驱动条件 (Competitor Rated Torques)

| 品牌与型号 | 标称工作扭矩 (N·m) | 峰值堵转扭矩 (N·m) | 驱动电机与供电条件 | 来源等级 | 来源出处 |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **Tedee PRO** | 2.0 N·m | 2.2 N·m (待核) | 无刷减速总成 · 内置 3000mAh 锂电池 | **官方标称** | [Tedee 官方技术规格页](https://tedee.com/product/tedee-black-smart-lock/) |
| **Tedee GO / GO2** | 1.6 N·m | 1.8 N·m (待核) | 有刷电机总成 · 3 节 CR123A 干电池 | **官方标称** | [Tedee GO2 官方规格页](https://tedee.com/product/tedee-go2-cylinder-bundle/) |
| **Nuki Smart Lock Ultra** | 2.0 N·m | 2.2 N·m (待核) | 无刷无齿槽超短轴电机 · 内置可充电电池包 | **官方标称** | [Nuki 官方技术规格页](https://nuki.io/en/smart-lock-ultra/) |
| **Nuki Smart Lock 3.0 / 4.0** | 1.2 N·m | 1.5 N·m (待核) | 空心杯减速电机 · 4 节 AA 电池 / Power Pack | **二手参考** | [Tedee 2022 博文评测](/zh/tedee-2022-smart-locks-compared) |
| **LOQED Touch Smart Lock** | 2.2 N·m | 2.5 N·m (待核) | 欧标多点重载总成 · 8 节 AA 碱性电池 | **工程假设** | 待核 (厂商官方说明书宣称) |
| **Danalock V3** | 1.5 N·m | 1.8 N·m (待核) | 行星齿轮减速箱 · 4 节 CR123A 电池 | **二手参考** | [Tedee 2022 博文评测](/zh/tedee-2022-smart-locks-compared) |
| **SwitchBot Lock Pro** | 1.5 N·m | 1.8 N·m (待核) | 步进自适应扭矩总成 · 4 节 AA / 专用电池 | **工程假设** | 待核 (厂商发布会宣称) |

### 表 C：动力总成余量匹配对照 (Powertrain Margin Matrix)

> **计算规则：** 匹配比值 = 竞品标称工作扭矩 ÷ 锁族需求上限阻力。比值 ≥ 1.0 代表理论动力储备充足；< 1.0 代表遇重载或密封胶条硬化时存在堵转卡滞风险。

| 门锁类型 / 需求阻力上限 | 推荐适配竞品型号 | 动力余量比值 (标称 ÷ 需求) | 传动余量评价与工程提示 |
| :--- | :--- | :---: | :--- |
| **美标单缸死锁 (上限 1.2 N·m)** | Tedee PRO (2.0 N·m) | **1.67** | 储备充裕，可耐受一定程度门扇下沉 |
| 美标单缸死锁 (上限 1.2 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **1.00** | 临界余量，安装时必须精确校准扣板间距 |
| 美标单缸死锁 (上限 1.2 N·m) | Danalock V3 (1.5 N·m) | **1.25** | 余量良好 |
| **欧标标准插芯锁 (上限 1.5 N·m)** | Tedee PRO (2.0 N·m) | **1.33** | 满足欧标常规 DIN 锁体回转需求 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Nuki Ultra (2.0 N·m) | **1.33** | 换芯直驱总成，动力传动链刚度高 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **0.80** | 余量低于 1.0，锁芯偏心摩擦时建议开重试 |
| **欧标多点联动锁 (上限 2.5 N·m)** | LOQED Touch (2.2 N·m) | **0.88** | 专为多点锁设计，遇极寒硬化需依赖电机峰值电流推拔 |
| 欧标多点联动锁 (上限 2.5 N·m) | Tedee PRO (2.0 N·m) | **0.80** | 需用户抬起把手完全释放天地钩预紧力 |
| 欧标多点联动锁 (上限 2.5 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **0.48** | 严禁在未抬把手门扇上强制电动落锁 |
| **日式插芯锁体 (上限 0.8 N·m)** | 所有标杆竞品型号均 ≥ 1.2 N·m | **≥ 1.50** | 动力储备极其充足，机构回转轻盈 |
"""

path = "content/pages/zh/torque-current-estimate.md"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

if "动力与扭矩全景工程对照表" not in c:
    c = c.strip() + "\n\n" + torque_section
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Added torque tables to:", path)
else:
    print("Torque tables already exist in:", path)
