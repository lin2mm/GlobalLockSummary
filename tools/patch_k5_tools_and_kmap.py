import re

tools_block_zh = """
<section class="tools-quick-access" style="margin: 2.5rem 0; padding: 1.5rem; background: var(--bg-surface-alt, #f8fafc); border: 1px solid var(--border-subtle, #e2e8f0); border-radius: 8px;">
  <h2 style="font-size: 1.25rem; margin-top: 0; color: #0f172a;">🛠️ 全局工程工具直达 (Engineering Tools)</h2>
  <p style="font-size: 0.9rem; color: #475569; margin-bottom: 1rem;">一键直达核心数据模型、工程图谱、矩阵规范与底层审计台账：</p>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
    <a href="/zh/knowledge-map" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🗺️ 工程知识图谱 (Knowledge Map)</a>
    <a href="/zh/engineering-matrices" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">📊 工程矩阵 M1/M2/M3 (Matrices)</a>
    <a href="/zh/competitors-timeline" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">⏳ 竞品总览与时间线 (Timeline)</a>
    <a href="/zh/data" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🏛️ 数据中心与质量审计 (Data Hub)</a>
  </div>
</section>
"""

tools_block_en = """
<section class="tools-quick-access" style="margin: 2.5rem 0; padding: 1.5rem; background: var(--bg-surface-alt, #f8fafc); border: 1px solid var(--border-subtle, #e2e8f0); border-radius: 8px;">
  <h2 style="font-size: 1.25rem; margin-top: 0; color: #0f172a;">🛠️ Engineering Tools Direct Access</h2>
  <p style="font-size: 0.9rem; color: #475569; margin-bottom: 1rem;">One-click direct access to data models, knowledge maps, matrices, and audits:</p>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
    <a href="/en/knowledge-map" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🗺️ Knowledge Map</a>
    <a href="/en/engineering-matrices" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">📊 Engineering Matrices M1/M2/M3</a>
    <a href="/en/competitors-timeline" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">⏳ Timeline & Benchmarks</a>
    <a href="/en/data" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🏛️ Data Hub & Audits</a>
  </div>
</section>
"""

# 1. Update Homepages
for lang, block in [("zh", tools_block_zh), ("en", tools_block_en)]:
    p = f"content/pages/{lang}/index.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    if "tools-quick-access" not in c:
        # insert right before closing or after task entries
        c = c.replace("</div>\n\n<section class=\"hero-portal\"", f"</div>\n\n{block}\n\n<section class=\"hero-portal\"")
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

# 2. Update Data pages
for lang, block in [("zh", tools_block_zh), ("en", tools_block_en)]:
    p = f"content/pages/{lang}/data.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    if "tools-quick-access" not in c:
        c = block + "\n\n" + c
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

# 3. Update knowledge-map.md with accurate status labels
for lang, note in [("zh", "（注：当前实现即时关键词搜索与全部分支一键展开/折叠；缩放平移与实体力导图为阶段 2 规划，标注为【未实现】）"),
                   ("en", "(Note: Instant keyword search and expand/collapse are implemented; Pan-zoom and force-directed graph are planned for Stage 2, marked as [Not Implemented])")]:
    p = f"content/pages/{lang}/knowledge-map.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    if "Not Implemented" not in c and "未实现" not in c:
        c = c.replace("## View B", f"{note}\n\n## View B")
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

print("Updated homepages, data pages, and knowledge map status.")
