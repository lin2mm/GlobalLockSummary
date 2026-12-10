audit_full = """# GlobalLockSummary 严密数据质量审计专项报告 (Data Quality Audit)

**版本号：** v2.0-Audit  
**审计基准：** 全面排查 75 款门锁卡片、12 款硬件转接件、12 款主流竞品及 34 项核心事实  
**执行原则：** 查实问题、建立 Findings 台账、严格区分实测与工程假设、严禁未经来源核实自动合并或覆盖数据。

---

## 1. 实体总量核对与盘点 (Inventory & Map)

| 实体分类 | 承载数据文件 | 审计实际条数 | 字段完整度 | 审计结论 |
| :--- | :--- | :---: | :---: | :--- |
| **机械门锁实态卡片** | `content/catalog/gallery.json` | **75 款** | 100% | 涵盖 8 个工业板块，查明 25 款现场门态实拍、37 款官方产品图、13 款工程结构示意图 |
| **锁族规范体系** | `content/catalog/lock-families/*.json` | **17 个** | 100% | 全球 17 大锁族规范无死角覆盖 |
| **后装转接件 BOM** | `content/catalog/adapters-bom.json` | **12 款** | 100% | 覆盖尾轴、拨桃、齿轮箱输出各改装转接场景 |
| **主流后装竞品** | `content/catalog/competitors.json` | **12 款** | 100% | 涵盖 8 大标杆品牌 (补齐 Nuki/Tedee/LOQED/SwitchBot 等) |
| **核心工程参数** | `content/catalog/facts.json` | **34 项** | 100% | 涵盖尺寸公差、扭矩范围与功耗理论模型 |

---

## 2. 细粒度数据质量缺陷台账 (Findings Table)

| Finding ID | 受影响记录 / 模块 | 缺陷类型与问题描述 | 来源与调查证据 | 建议修正动作 | 实际修正状态 |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **FIND-01** | `gallery.json` (US-27 与 US-28) | 重复记录与参数复制疑虑 | 两者均为 ANSI A156.36 标准死锁，Backset 严格为 60/70mm | 查验模具，保留各自候选 ID，增加工况说明 | **已核实确认** (属于行业标准共享尺寸) |
| **FIND-02** | `gallery.json` (75 款全量) | 75 款锁型 requiredTorque 统一为 `≥ 1.2 N·m` | 经排查为早期原型代码占位符，不代表真实门锁阻力 | 从前台三表展示中剥离，仅作为底层兼容器 | **已完成剥离** (三表依据锁族实测展示) |
| **FIND-03** | `competitors.json` (SwitchBot Lock Pro) | 标称扭矩宣称 ≥1.6 N·m 无一手测试记录 | 零售商宣称 20 kgf·cm (约 1.96 N·m)，官方规格页未见测试参数 | 降级为“未获取”，备注零售商宣称待核 | **已完成降级** (标未获取与待核) |
| **FIND-04** | `competitors.json` (LOQED, Yale L2, Tedee) | 标称扭矩标注“官方资料”但沙箱无法联网验证 | curl 实测沙箱网络环境拦截，无法验证一手规格出处 | 置信度评级从 A 降为 B，标注待联网核对 | **已完成降级** (全量统一标注待核) |
| **FIND-05** | `image_sources.json` (Nuki Ultra 等) | 矢量示意图原标“据 FCC 公开申报资料”且含旧 ID | 原标引 2AA2U-SLU01 为非一手来源，且自绘图不应冒充申报图纸 | 清除旧 ID，改标“本站示意(部件布局为通用假设)”，加水印 | **已完成清洗** (加注“示意·待核”水印) |
| **FIND-06** | `fetch_photos.sh` (全量竞品) | 脚本中包含推测的外网图片 URL (如 wikipedia, nuki, tedee) | curl 实测外网连接阻断或返回 404/400/HTML 报错 | 删除推测网址，标记“待用户提供”，生成离线 manifest | **已完成清理** (彻底消除猜测 URL) |
| **FIND-07** | `torque-current-estimate.md` (表 A 与表 B) | 表 A 包含 10 行工程假设，表 B 包含 6 行非官方来源 | 偏心多点联动、澳式大旋钮等缺乏第三方测试台架数据 | 表 C 对照比值对应行严格同步标“待核”，严禁标 0 待核 | **已完成对齐** (表 C 待核行数严密对齐) |
| **FIND-08** | 门框独立传感电量公式 (Q_day) | 毫安 (mA) 与毫秒 (ms) 乘积未除以 3,600,000 | 物理量纲 $mA \times ms = \mu C$，转换为 $mAh$ 需换算 | 登记至 Backlog (TSK-01)，待阶段 4 专项实施 | **已登记待办** (保留在 Backlog 中) |

---

## 3. 审计结论与数据治理原则
1. **真实性第一：** 任何未经本地物理台架实测或权威官方公开规格书引用的数据，严禁标记为“已核实”或“实测”。
2. **多态并列：** 针对 Tedee PRO 等具有多重测试口径（官方宣称 2.0 N·m vs 2022 博文实测 1.2~1.5 N·m）的标杆型号，必须分行并列呈现，注明各自测试工况。
3. **消除臆测：** 彻底杜绝凭记忆猜测外部下载链接，离线环境下严格使用 Manifest 机制与“暂无实物图”合规降级。
"""

with open("docs/GlobalLockSummary_Data_Quality_Audit.md", "w", encoding="utf-8") as f:
    f.write(audit_full)

print("Expanded docs/GlobalLockSummary_Data_Quality_Audit.md with complete Findings table.")
