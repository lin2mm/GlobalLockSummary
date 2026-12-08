# 1. Update 01_METHODOLOGY_AND_CONTEXT_MEMORY.md
with open("docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md", "r", encoding="utf-8") as f:
    c = f.read()

# Fix Rule 61 conflict -> Rule 62
c = c.replace("| **61** | 第五轮工程研发与数据真实性严密准则", "| **62** | 第五轮工程研发与数据真实性严密准则 (K11 Rigor Rules)")

# Mark row 11 as superseded by row 14
c = c.replace("| **11** | 一键直接下载工作区沉淀文件 | 部署 `/assets/downloads/` 静态服务并在 Data Hub 提供点击直接下载 |",
              "| **11** | 【已废止：被第 14 条取代】一键直接下载工作区沉淀文件 | [已废止] 依第 14 条内外绝对物理隔离红线要求，禁止前端挂载内部下载；工作区沉淀仅保留在 Git 仓库内部 |")

with open("docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md", "w", encoding="utf-8") as f:
    f.write(c)

# 2. Update METHODOLOGY_AND_CONTEXT_MEMORY.md header notice
header_notice = """<!-- 
【历史归档声明】
本文件为早期 5 大板块历史副本，已被 docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md 完全取代。
本文件保留用于审计回溯，切勿在此进行增量业务迭代！
-->
"""
with open("docs/METHODOLOGY_AND_CONTEXT_MEMORY.md", "r", encoding="utf-8") as f:
    old_c = f.read()

if "【历史归档声明】" not in old_c:
    with open("docs/METHODOLOGY_AND_CONTEXT_MEMORY.md", "w", encoding="utf-8") as f:
        f.write(header_notice + "\n" + old_c)

print("Updated Rule 62, Item 11 status, and METHODOLOGY header.")
