# GlobalLockSummary 数据源维护规范 (DATA_MAINTENANCE.md)

本指南面向知识库维护者与五金数据贡献者，规定条目新增流程、字段含义、数据校验与更新日志规则。

---

## 1. 核心数据文件结构

- `content/catalog/gallery.json`：实物门锁档案列表（唯一 ID 命名如 `US-01`、`EU-19`、`UK-02`）。
- `content/catalog/facts.json`：事实参数卡元数据（`fact_id`、数值单位、适用条件、可信度 Tier A~E、来源 ID、关联锁族、详情页路径与锚点）。
- `content/catalog/sources.json`：标准文献与官方技术白皮书来源（`source_id`、出版机构、出版日期、可信度、官方外链）。
- `content/catalog/standards.json`：全球门窗五金国家与国际标准体系。
- `content/catalog/retrofit-index.json`：9 大改装设计分支全景索引树。

---

## 2. 字段说明与规则

### gallery.json 核心字段
- `id` (字符串, 必填): 唯一大区编号，如 `EU-19`。
- `candidateId` (字符串, 必填): 规范化英文 slug，如 `yale_bs3621_5_lever_mortice`。
- `familyId` (字符串, 必填): 所属锁族，必须在 `content/catalog/lock-families/` 中存在对应 JSON。
- `title` (对象, 必填): 双语名称 `{ "zh": "...", "en": "..." }`。
- `status` (字符串, 必填): `verified`（已核实）或 `needs-review`（待核实测）。
- `tierClass` (字符串): 可信度评级，如 `Tier A`、`Tier B`、`Tier E`。

### facts.json 核心字段
- `fact_id` (字符串, 必填): 格式 `fact-<topic>-<slug>`。
- `tier` (字符串, 必填): `A`（一手标准正文）、`B`（厂商白皮书/需对照正文）、`C`（厂商博客/横评）、`D`（工程假设）、`E`（未获取/需实测）。
- `source_id` (字符串, 必填): 必须在 `sources.json` 中存在对应 ID。

---

## 3. 本地校验命令

每次修改数据后，必须在终端执行自动化校验脚本：
```bash
node tools/validate_catalog.mjs
npm test
```
若存在缺失必填字段、重复 ID 或无效引用，命令将直接报错中断。

---

## 4. 更新日志与统计原则

- **收录数非销量说明**：全站统计展示的“本库收录数”仅代表本知识库已收录整理的机械门锁型号样本量，**严禁宣称或暗示代表任何市场份额、普及率或电商销量排名**。
- **销量排名规范**：针对电商或零售市场，一律标注“暂无可靠公开数据”，杜绝主观臆造排名。
