import json

with open('content/catalog/retrofit-index.json', 'r', encoding='utf-8') as fp:
    tree = json.load(fp)

# 1. Generate /data/retrofit-index.txt (Markdown style text tree using ├──, └──, │)
txt_lines = ["# Retrofit Master Index Architecture Tree (9 Branches)"]
txt_lines.append("")

for b_idx, b in enumerate(tree):
    b_is_last = (b_idx == len(tree) - 1)
    b_prefix = "└── " if b_is_last else "├── "
    b_name = f"{b['name']['zh']} / {b['name']['en']} [Tier {b.get('tier', 'A')}]"
    txt_lines.append(f"{b_prefix}{b_name}")

    children = b.get('children', [])
    for c_idx, c in enumerate(children):
        c_is_last = (c_idx == len(children) - 1)
        indent = "    " if b_is_last else "│   "
        c_prefix = "└── " if c_is_last else "├── "
        status_str = f"[{c['status']['zh']} / Tier {c.get('tier', 'A')}]"
        link_str = f"-> {c.get('link')}" if c.get('link') else "[待建 / Pending]"
        txt_lines.append(f"{indent}{c_prefix}{c['id']} {c['name']['zh']} ({c['name']['en']}) {status_str} {link_str}")

txt_content = "\n".join(txt_lines) + "\n"

with open('_site/data/retrofit-index.txt', 'w', encoding='utf-8') as fp:
    fp.write(txt_content)

with open('content/data/retrofit-index.txt', 'w', encoding='utf-8') as fp:
    fp.write(txt_content)

print("Generated /data/retrofit-index.txt cleanly!")

# 2. Generate HTML tree for /zh/retrofit-index.md and /en/retrofit-index.md
# Must use <details open> for branches, nested <ul> + CSS pseudo-elements for branch lines
def build_html_page(lang):
    is_zh = (lang == 'zh')
    header_title = "后装智能锁改装设计全景索引树 (Retrofit Master Index)" if is_zh else "Retrofit Master Index Tree (9 Engineering Branches)"
    header_desc = "覆盖智能锁改装设计的 9 大核心主干索引：支持边界、锁型识别、几何量测、扭矩力学、电气动力、门框传感、无线生态与准入合规。" if is_zh else "Comprehensive 9-branch engineering taxonomy for retrofit smart locks: scope boundaries, lock identification, kinematics, torque dynamics, electrical drive, sensing, protocols, and market compliance."

    tree_html = []
    tree_html.append('<div class="retrofit-tree-hierarchy" style="margin-top: 20px;">')

    for b in tree:
        b_name = b['name'][lang]
        b_summary = b['summary'][lang]
        b_tier = b.get('tier', 'A')
        b_id = b['id']

        tree_html.append(f'''
<details class="tree-branch" id="{b_id}" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 {b_name}</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      {b['status'][lang]} (Tier {b_tier})
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>{'核心要点：' if is_zh else 'Core Scope: '}</b>{b_summary}
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">''')

        children = b.get('children', [])
        for c_idx, c in enumerate(children):
            c_name = c['name'][lang]
            c_id = c['id']
            c_link = c.get('link' if is_zh else 'linkEn') or c.get('link')
            c_tier = c.get('tier', 'A')
            c_status = c['status'][lang]

            link_html = ""
            if c_link:
                link_text = "详情 ↗" if is_zh else "Details &#8599;"
                aria_lbl = "在新标签页打开" if is_zh else "opens in a new tab"
                link_html = f' <a href="{c_link}" target="_blank" rel="noopener noreferrer" aria-label="{c_name} ({aria_lbl})" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">{link_text}</a>'
            else:
                link_html = f' <span style="color: #94a3b8; font-size: 0.80rem; margin-left: 8px;">[{"待建" if is_zh else "Pending"}]</span>'

            tree_html.append(f'''
        <li class="tree-node-item" id="{c_id}" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">{c_id}</span>
          <span style="font-weight: 600; color: #0f172a;">{c_name}</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            {c_status} (Tier {c_tier})
          </span>
          {link_html}
        </li>''')

        tree_html.append('''
      </ul>
    </div>
  </div>
</details>''')

    tree_html.append('</div>')

    copy_btn_text = "📋 复制纯文本树 (Copy Text Tree)" if is_zh else "📋 Copy Plain Text Tree"
    download_link_text = "查看纯文本树文件 (/data/retrofit-index.txt) ↗" if is_zh else "View Raw Plain Text Tree (/data/retrofit-index.txt) &#8599;"

    full_page = f'''---
title: "{header_title}"
description: "{header_desc}"
layout: "default"
lang: "{lang}"
slug: "retrofit-index.html"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
  <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">
      🌳 {'改装设计全景索引导航树 (Retrofit Master Index)' if is_zh else 'Retrofit Master Index Architecture Tree'}
    </h2>
    <p style="margin: 0; font-size: 0.88rem; color: #475569;">
      {'覆盖智能锁后装工程的 9 大主干分支与 42 个叶子设计节点。分支采用竖线连线展示，叶子节点均打通对应设计详情页与来源文献；新标签页独立浏览。' if is_zh else 'Comprehensive 9-branch engineering taxonomy comprising 42 leaf design nodes. Rendered with hierarchical tree branches, linking directly to technical specifications and literature sources in new tabs.'}
    </p>
    <div style="display: flex; gap: 12px; align-items: center; margin-top: 14px; flex-wrap: wrap;">
      <button id="copy-tree-btn" type="button" style="padding: 6px 14px; background: #0f172a; color: #fff; border: 1px solid #0f172a; border-radius: 4px; font-size: 0.82rem; font-weight: 600; cursor: pointer;">
        {copy_btn_text}
      </button>
      <a href="/data/retrofit-index.txt" target="_blank" rel="noopener noreferrer" style="font-size: 0.82rem; color: #2563eb; text-decoration: underline;">
        {download_link_text}
      </a>
      <span id="copy-tree-status" style="font-size: 0.80rem; font-weight: 600; color: #16a34a;"></span>
    </div>
  </div>

  <style>
    .tree-node-list::before {{
      content: "";
      position: absolute;
      top: 0;
      bottom: 12px;
      left: 6px;
      width: 2px;
      background: #cbd5e1;
    }}
    .tree-node-item::before {{
      content: "";
      position: absolute;
      top: 16px;
      left: 6px;
      width: 12px;
      height: 2px;
      background: #cbd5e1;
    }}
  </style>

  {''.join(tree_html)}
</div>

<script>
  (function() {{
    var btn = document.getElementById('copy-tree-btn');
    var status = document.getElementById('copy-tree-status');
    if (btn) {{
      btn.addEventListener('click', function() {{
        fetch('/data/retrofit-index.txt')
          .then(function(r) {{ return r.text(); }})
          .then(function(txt) {{
            navigator.clipboard.writeText(txt).then(function() {{
              if (status) {{
                status.textContent = '{ "已复制纯文本树！" if is_zh else "Text tree copied!" }';
                setTimeout(function() {{ status.textContent = ''; }}, 3000);
              }}
            }});
          }})
          .catch(function() {{
            window.open('/data/retrofit-index.txt', '_blank');
          }});
      }});
    }}
  }})();
</script>
'''
    with open(f'content/pages/{lang}/retrofit-index.md', 'w', encoding='utf-8') as fp:
        fp.write(full_page)
    print(f"Generated content/pages/{lang}/retrofit-index.md")

build_html_page('zh')
build_html_page('en')

