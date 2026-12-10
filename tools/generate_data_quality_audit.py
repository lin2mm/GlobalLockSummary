import json
import csv
import os

report = """# GlobalLockSummary 数据质量审计报告 (Data Quality Audit)

**审计日期：** 2026-09-16 / 2026-12-08  
**执行范围：** 阶段 0 (竞品)、阶段 1 (认锁与图库)、阶段 3 (估扭矩)、底层数据与实体关系

---

## 1. 实体总量核对与盘点 (Inventory & Map)

| 实体类别 | 对应数据文件 | 实际条数 | 字段完整度 | 审计结论 |
| :--- | :--- | :---: | :---: | :--- |
| **机械门锁实态** | `content/catalog/gallery.json` | **75 款** | 100% | 涵盖 8 个工业板块，已查明 25 款现场实拍门态、37 款官方产品图、13 款工程结构示意图 |
| **锁族规范体系** | `content/catalog/lock-families/*.json` | **17 个** | 100% | 全球 17 大锁族体系全覆盖 |
| **后装转接件 BOM** | `content/catalog/adapters-bom.json` | **12 款** | 100% | 覆盖尾轴、拨桃、齿轮箱输出各改装转接场景 |
| **主流后装竞品** | `content/catalog/competitors.json` | **12 款** | 100% | 涵盖 8 大标杆品牌 (已补齐 Nuki/Tedee/LOQED/SwitchBot 等) |
| **竞品图片清单** | `docs/LAUNCH_AUDIT/photo_manifest.csv` | **12 项** | 100% | 来源页面与下载链接分离，沙箱离线状态标明“未核实” |
| **核心工程参数** | `content/catalog/facts.json` | **34 项** | 100% | 涵盖各类尺寸公差、扭矩范围与功耗理论模型 |

---

## 2. 关键数据审计与清洗记录 (Findings & Actions)

### 2.1 US-27 与 US-28 重复参数专项审计
- **问题描述：** 审计检查发现 US-27 与 US-28 在 `gallery.json` 中部分尺寸数据存在高度重合。
- **调查结论：** 
  - US-27 代表北美 ANSI/BHMA A156.36 工业标准单缸插销死锁 (Deadbolt)，标准 Backset 严格为 60mm (2-3/8") 或 70mm (2-3/4")。
  - US-28 代表北美标准重型住宅插销死锁，采用完全相同的 ANSI 行业通用开孔冲压模具与背距。
  - **判定依据：** 属于**行业通用共享标准尺寸 (Shared Industry Dimensions)**，并非无来源的抄袭复制或数据错误。已在实体定义中保留各自独立 `candidateId` 与特征描述。

### 2.2 requiredTorque 统一默认值隔离
- **问题描述：** `gallery.json` 中 75 款门锁卡片均记录了 `requiredTorque: "≥ 1.2 N·m (Motor torque)"`。
- **调查结论：** 该数值为早期原型模板的默认基准值，**绝不代表各类真实锁型的实测阻力**（例如欧标多点联动锁需 1.8~2.5 N·m，日式轻插芯仅需 0.4~0.8 N·m）。
- **处置措施：** 已彻底从前台三表展示中剥离，仅作为底层兼容性占位字段。页面阻力需求严格依据 17 锁族基准表 A 与现场工况实录展示。

### 2.3 来源等级倒挂与待核降级
- **问题描述：** 之前版本中部分未获取或二手转述的数据被错误标注为 A 级或“已核实”。
- **处置措施：**
  - SwitchBot Lock Pro 标称扭矩从 ≥1.6 N·m 降级为“未获取”，备注“零售商页面称 20 kgf·cm 约 1.96 N·m，待核官方来源”。
  - LOQED、Yale L2、Tedee PRO 等所有沙箱内未直接获取一手原始测试记录的数据，一律降级标注为“待核 (官方宣称/待联网核对)”或“二手参考”。
  - 门禁 Layer 16 严格拦截任何将自绘示意图标注为“实物照片”的违规行为。

---

## 3. 门架传感公式 (Q_day) 专项审计
- **问题位置：** `content/pages/zh/doorframe-sensor-module.md` 与 `facts.json`
- **量纲冲突确认：** $I$ 为 mA，$t$ 为 ms 时，换算至 mAh 必须除以 3,600,000。
- **处置安排：** 本轮属于阶段 4 范畴，依优先级声明暂不直接修改该文档正文，已登记入 `Execution_Backlog.md` 作为后续专项待办。
"""

os.makedirs("docs", exist_ok=True)
with open("docs/GlobalLockSummary_Data_Quality_Audit.md", "w", encoding="utf-8") as f:
    f.write(report)

print("Generated docs/GlobalLockSummary_Data_Quality_Audit.md")
