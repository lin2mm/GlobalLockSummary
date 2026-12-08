import json
import csv
import os

doc_content = """# GlobalLockSummary 统一工程矩阵规范 (Engineering Matrices: M1, M2, M3)

> **术语隔离与对应关系说明：**
> - **旧表 A / B / C（位于扭矩测算页）：** 旧表 A = 锁族门锁阻力需求、旧表 B = 竞品标称扭矩、旧表 C = 动力总成余量比值。
> - **全新工程矩阵 M1 / M2 / M3：** 面向全站底层实体架构，通过共享主外键 `lock_model_id`、`load_test_id`、`adapter_id`、`evidence_id` 联通，直接消除信息孤岛。

---

## 矩阵 M1：锁型兼容性矩阵 (Lock Compatibility Matrix)

**目标：** 判定指定物理门锁型号在免打孔/无损前提下是否支持后装智能锁加装。

| 字段名 | 字段类型 | 实体引用/外键 | 枚举与约束 | 字段定义与工程说明 |
| :--- | :--- | :--- | :--- | :--- |
| `lock_model_id` | string (PK) | `gallery.json#id` | 如 `US-27`, `EU-19` | 门锁型号唯一识别码 |
| `region_id` | string | `regions` | `na`, `europe5`, `sea` 等 | 目标地理大区 |
| `lock_family_id` | string (FK) | `lock-families/*.json` | 如 `us-deadbolt` | 所属 17 大锁族规范 |
| `measurement_ids`| array | `measurements` | `[backset, pz, cyl_ab]` | 关联尺寸组 ID |
| `mechanical_interface` | string | - | `tailpiece`, `cam`, `turn` | 动力回转物理驱动接口 |
| `retrofit_arch_id` | string (FK) | `retrofit-architectures` | `key-clamp`, `tailpiece-adapter` | 推荐加装改装方案 |
| `adapter_ids` | array (FK) | `adapters-bom.json#id` | `[ADP-01, ADP-03]` | 候选转接配件清单 |
| `compatibility_status` | string | - | `Verified Compatible`<br>`Conditionally Compatible`<br>`Incompatible`<br>`Unknown` | 兼容性最终评定结论（无确凿实测数据一律标 Unknown，严禁直接推及全族） |
| `conditions` | string | - | 文本描述 | 兼容所需先决条件（如要求锁芯外凸 ≥3mm） |
| `exclusions` | string | - | 文本描述 | 明确排除工况（如天地钩生锈卡死不可用） |
| `evidence_ids` | array (FK) | `evidence` | `[EVD-0102]` | 支撑兼容评定的台架与工单证据链 ID |

---

## 矩阵 M2：锁型–阻力–动力总成矩阵 (Lock-Torque-Motor Matrix)

**目标：** 计算门锁机构运行阻力矩，指导无刷/有刷减速电机、齿轮箱减速比与供电峰值选型。

| 字段名 | 字段类型 | 实体引用/外键 | 取值范例 | 字段定义与工程说明 |
| :--- | :--- | :--- | :--- | :--- |
| `lock_model_id` | string (PK) | `gallery.json#id` | `EU-19` | 门锁型号唯一标识 |
| `load_test_id` | string (FK) | `test-records` | `LT-EU-19-01` | 关联台架测试记录（无实测写未获取） |
| `operating_torque` | string / float | - | `0.8 ~ 1.5 N·m` | 标称工作阻力矩（gallery 统一的 1.2 是默认占位符，不得假作实测） |
| `peak_torque` | string / float | - | `2.2 N·m` | 锁舌卡阻工况峰值阻力矩 |
| `rpm` | float | - | `15 ~ 30 RPM` | 锁芯输出轴目标转速 |
| `motor_id` | string (FK) | `motors` | `BLDC-2418` | 推荐候选驱动电机型号 |
| `gearbox_id` | string (FK) | `gearboxes` | `PL-1:120` | 行星齿轮减速箱型号 |
| `gear_ratio` | float | - | `120.0` | 减速机构总减速比 |
| `voltage` | float | - | `6.0 V` | 供电额定工作电压 |
| `operating_current`| float | - | `350 mA` | 额定工作动态电流 |
| `peak_current` | float | - | `1800 mA` | 电机最大堵转峰值电流 |
| `efficiency` | float | - | `0.65` | 传动链综合机械效率 |
| `battery_capacity`| string | - | `4x AA / 2500mAh` | 标配电池组容量 |
| `estimated_battery_life`| string | - | `6~10 个月 (基于假设)` | 理论推导服役期（必须明确标明工程假设） |
| `test_conditions` | string | - | `20°C 干燥无卡阻` | 测定物理环境与门扇对准状态 |
| `verification_status`| string | - | `官方规格 / 估算 / 台架实测 / 未获取` | 数据来源置信度状态 |
| `evidence_ids` | array (FK) | `evidence` | `[EVD-TRQ-03]` | 对应实验数据记录 |

---

## 矩阵 M3：锁型–转接件–制造工艺矩阵 (Lock-Adapter-Manufacturing Matrix)

**目标：** 评估免换锁改装适配件的机械几何接口、加工工艺选择、BOM 成本与装配公差。

| 字段名 | 字段类型 | 实体引用/外键 | 取值范例 | 字段定义与工程说明 |
| :--- | :--- | :--- | :--- | :--- |
| `lock_model_id` | string (PK) | `gallery.json#id` | `US-27` | 目标适配门锁型号 |
| `adapter_id` | string (PK) | `adapters-bom.json#id` | `ADP-03-TAILPIECE` | 对应 12 款转接件之一 |
| `interface_geometry`| string | - | `扁平尾轴 8×3mm` | 门锁侧连接机构物理几何形状 |
| `CAD_reference` | string | - | `CAD-ADP-03.step` | 3D 机械结构模型代号 |
| `dimensions` | string | - | `⌀35 × 22 mm` | 转接件外轮廓机械尺寸 |
| `tolerances` | string | - | `±0.15 mm` | 关键配合间隙公差 |
| `material` | string | - | `PA66+30%GF / 6061-T6` | 候选工程塑料或金属材质 |
| `BOM` | string | - | `转接套*1 + M3螺栓*2` | 组装物料清单清单定义 |
| `manufacturing_process_id`| string | - | `PROC-INJECTION-01` | 制造候选方案代码 |
| `manufacturing_method`| string | - | `注塑模具 / CNC精密铣削`| 加工制造方法（候选方案，需根据批量选定） |
| `supplier` | string | - | `未核实 / 候选制造厂` | 供应商来源（仅在实物打样通过后登记） |
| `prototype_status` | string | - | `3D打印功能手板已验证` | 打样验证当前阶段 |
| `test_record_id` | string (FK) | `test-records` | `FATIGUE-ADP-03` | 100,000次旋转疲劳测试台账 |
| `evidence_ids` | array (FK) | `evidence` | `[EVD-MFG-01]` | 尺寸质检与实测报告 ID |

---

## 4. 共享实体 ID 与跨矩阵关联链路

```text
[ Lock Model (lock_model_id) ]
       ├── (1:N) ──> [ M1 兼容评定 (compatibility_status, retrofit_arch_id) ]
       │                    └── (N:M) ──> [ M3 转接件 (adapter_id) ]
       │                                         └──> [ 制造工艺 (manufacturing_method) ]
       └── (1:N) ──> [ M2 阻力与动力 (operating_torque, peak_torque) ]
                            └── (1:N) ──> [ 电机与齿轮箱 (motor_id, gearbox_id) ]
                                                 └──> [ 供电计算 (peak_current, Q_day) ]
```
"""

os.makedirs("docs", exist_ok=True)
with open("docs/Engineering_Matrices.md", "w", encoding="utf-8") as f:
    f.write(doc_content)

print("Generated docs/Engineering_Matrices.md")
