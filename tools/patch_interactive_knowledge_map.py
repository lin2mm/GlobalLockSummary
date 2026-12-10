with open("content/pages/zh/knowledge-map.md", "r", encoding="utf-8") as f:
    zh = f.read()

with open("content/pages/en/knowledge-map.md", "r", encoding="utf-8") as f:
    en = f.read()

interactive_widget_zh = """
<!-- Interactive Search & Filter Component for Engineering Knowledge Map -->
<div class="knowledge-map-filter" style="margin: 20px 0; padding: 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
  <div style="font-size: 0.92rem; font-weight: 700; color: #0b1d47; margin-bottom: 8px;">🔍 交互搜索与节点过滤</div>
  <div style="display: flex; gap: 10px; flex-wrap: wrap;">
    <input type="text" id="kmap-search-input" placeholder="输入节点关键词 (如: 锁族, 扭矩, 尾轴, Nuki)..." style="flex: 1; min-width: 240px; padding: 8px 12px; border: 1.5px solid #cbd5e1; border-radius: 6px; font-size: 0.88rem;" oninput="filterKnowledgeMap(this.value)">
    <button onclick="toggleAllBranches(true)" style="padding: 8px 14px; background: #0284c7; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">全部展开</button>
    <button onclick="toggleAllBranches(false)" style="padding: 8px 14px; background: #64748b; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">全部折叠</button>
  </div>
  <div id="kmap-search-status" style="margin-top: 8px; font-size: 0.78rem; color: #64748b;"></div>
</div>

<script>
function filterKnowledgeMap(query) {
  const q = query.trim().toLowerCase();
  const details = document.querySelectorAll('#tree-view details, #relational-view > div > div');
  let matched = 0;
  details.forEach(el => {
    const text = el.textContent.toLowerCase();
    if (!q || text.includes(q)) {
      el.style.display = '';
      if (q && el.tagName === 'DETAILS') el.open = true;
      matched++;
    } else {
      el.style.display = 'none';
    }
  });
  const status = document.getElementById('kmap-search-status');
  if (status) {
    status.textContent = q ? `匹配到 ${matched} 个相关知识节点` : '';
  }
}

function toggleAllBranches(open) {
  document.querySelectorAll('#tree-view details').forEach(d => {
    d.open = open;
  });
}
</script>
"""

interactive_widget_en = """
<!-- Interactive Search & Filter Component for Engineering Knowledge Map -->
<div class="knowledge-map-filter" style="margin: 20px 0; padding: 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
  <div style="font-size: 0.92rem; font-weight: 700; color: #0b1d47; margin-bottom: 8px;">🔍 Interactive Search &amp; Filter</div>
  <div style="display: flex; gap: 10px; flex-wrap: wrap;">
    <input type="text" id="kmap-search-input" placeholder="Search node keywords (e.g. Backset, Torque, Tailpiece, Nuki)..." style="flex: 1; min-width: 240px; padding: 8px 12px; border: 1.5px solid #cbd5e1; border-radius: 6px; font-size: 0.88rem;" oninput="filterKnowledgeMap(this.value)">
    <button onclick="toggleAllBranches(true)" style="padding: 8px 14px; background: #0284c7; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">Expand All</button>
    <button onclick="toggleAllBranches(false)" style="padding: 8px 14px; background: #64748b; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">Collapse All</button>
  </div>
  <div id="kmap-search-status" style="margin-top: 8px; font-size: 0.78rem; color: #64748b;"></div>
</div>

<script>
function filterKnowledgeMap(query) {
  const q = query.trim().toLowerCase();
  const details = document.querySelectorAll('#tree-view details, #relational-view > div > div');
  let matched = 0;
  details.forEach(el => {
    const text = el.textContent.toLowerCase();
    if (!q || text.includes(q)) {
      el.style.display = '';
      if (q && el.tagName === 'DETAILS') el.open = true;
      matched++;
    } else {
      el.style.display = 'none';
    }
  });
  const status = document.getElementById('kmap-search-status');
  if (status) {
    status.textContent = q ? `Matched ${matched} knowledge nodes` : '';
  }
}

function toggleAllBranches(open) {
  document.querySelectorAll('#tree-view details').forEach(d => {
    d.open = open;
  });
}
</script>
"""

if "kmap-search-input" not in zh:
    zh = zh.replace('<h2 id="tree-view">', interactive_widget_zh + '\n<h2 id="tree-view">')
    with open("content/pages/zh/knowledge-map.md", "w", encoding="utf-8") as f:
        f.write(zh)

if "kmap-search-input" not in en:
    en = en.replace('<h2 id="tree-view">', interactive_widget_en + '\n<h2 id="tree-view">')
    with open("content/pages/en/knowledge-map.md", "w", encoding="utf-8") as f:
        f.write(en)

print("Injected interactive search, expand/collapse script into knowledge-map pages (F6).")
