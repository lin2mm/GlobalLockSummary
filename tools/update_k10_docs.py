import re

# Update docs/Information_Architecture.md and docs/Data_Quality_Audit.md
arch_content = """# GlobalLockSummary 网站信息架构规范 (Information Architecture)

**版本号：** v2.1-Public  
**覆盖范围：** 六大顶层导航栏目、七步工程研发闭环、全站数据图谱与底层质量审计台账。

---

## 1. 顶层导航栏目映射逻辑

| 导航标签 (Zh / En) | 对应 URL | 核心职能 | 阶段映射 | 最短点击深度 |
| :--- | :--- | :--- | :--- | :---: |
| **锁型图鉴 / Locks** | `/zh/catalog` | 75 款门锁卡片展示与多维度筛选 | 阶段 1 · 认我的锁 | **1** |
| **选型向导 / Wizard** | `/zh/wizard` | 决策树交互识别、21,952 条路径遍历 | 阶段 1 · 认我的锁 | **1** |
| **后装转接 / Adapters**| `/zh/adapters` | 12 款机械转接套件、BOM 表与配合公差 | 阶段 3 · 转接件设计 | **1** |
| **竞品研究 / Competitors**| `/zh/competitors` | 12 款主流竞品代际演进与架构分类 | 阶段 0 · 看竞品 | **1** |
| **数据中心 / Data Hub** | `/zh/data` | 工程矩阵 M1/M2/M3、知识图谱与质量台账 | 全生命周期支撑 | **1** |
| **安装实录 / Installation**| `/zh/installation-cases` | 41 项实态工单与施工避坑指引 | 阶段 5/6 · 装机测试 | **1** |

---

## 2. 公开页面拓扑与最大点击深度规范
所有新增工程页面（`/zh/site-architecture`, `/zh/data-quality`, `/zh/engineering-matrices`, `/zh/knowledge-map`）均挂载于首页“工程工具直达”区块及数据中心页，确保全站任何详情页自首页点击深度严密控制在 **≤ 3 次** 以内。
"""

with open("docs/Information_Architecture.md", "w", encoding="utf-8") as f:
    f.write(arch_content)

print("Updated docs/Information_Architecture.md")
