import json

with open("content/catalog/competitors.json", "r", encoding="utf-8") as f:
    comps = json.load(f)

print(f"Loaded {len(comps)} competitors from JSON.")

def generate_table(is_zh):
    if is_zh:
        html = """
## 全部竞品工程清单 (All Documented Competitors)

<div style="overflow-x: auto; margin-bottom: 24px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff;">
      <th style="padding: 10px; border: 1px solid #cbd5e1;">品牌</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">型号与代际</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">工程详情页</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">标称工作扭矩</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">来源等级</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">实物图状态</th>
    </tr>
  </thead>
  <tbody>
"""
        rows = [
            ("Nuki", "Smart Lock 3.0 / 3.0 Pro (Gen 3)", "/zh/competitors-nuki-3", "≥ 1.2 N·m", "官方资料", "自绘示意图"),
            ("Nuki", "Smart Lock 4.0 Pro (Gen 4)", "/zh/competitors-nuki-4-pro", "≥ 1.2 N·m (堵转1.5)", "官方资料", "自绘示意图"),
            ("Nuki", "Smart Lock Ultra (Gen 5)", "/zh/competitors-nuki-smart-lock-ultra", "≥ 1.8 N·m", "二手参考", "自绘示意图"),
            ("Tedee", "Tedee PRO (Gen 2)", "/zh/competitors-tedee-pro", "2.0 N·m (标称) / 1.2~1.5 N·m (博文)", "官方资料 / 二手参考", "自绘示意图"),
            ("Tedee", "Tedee GO (Gen 3)", "/zh/competitors-tedee-go", "≥ 1.6 N·m", "官方资料", "自绘示意图"),
            ("Tedee", "Tedee GO2 (Gen 4)", "/zh/competitors-tedee-go2", "≥ 1.6 N·m", "官方资料", "自绘示意图"),
            ("LOQED", "Touch Smart Lock (Gen 1)", "/zh/competitors-loqed-touch", "≥ 2.0 N·m", "官方资料", "自绘示意图"),
            ("SwitchBot", "Lock Pro (Gen 2)", "/zh/competitors-switchbot-lock-pro", "≥ 1.6 N·m", "官方资料", "自绘示意图"),
            ("Danalock", "Danalock V3 (Gen 3)", "/zh/competitors-danalock-v3", "≥ 1.5 N·m", "二手参考", "自绘示意图"),
            ("Yale", "Linus L2 (Gen 2)", "/zh/competitors-yale-linus-l2", "≥ 1.6 N·m", "官方资料", "自绘示意图"),
            ("August", "Wi-Fi Smart Lock (Gen 4)", "/zh/competitors-august-wifi", "未获取", "未获取", "自绘示意图"),
            ("Level", "Level Bolt (Gen 1)", "/zh/competitors-level-bolt", "未获取", "未获取", "自绘示意图"),
        ]
        for brand, model, link, torque, src, img in rows:
            badge_bg = "#f0fdf4" if src == "官方资料" else ("#fefce8" if src == "二手参考" else "#f1f5f9")
            badge_color = "#166534" if src == "官方资料" else ("#854d0e" if src == "二手参考" else "#475569")
            html += f"""    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">{brand}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">{model}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="{link}" style="color: #2563eb; font-weight: 600;">查看详情 →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">{torque}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: {badge_bg}; color: {badge_color}; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">{src}</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">{img}</span></td>
    </tr>\n"""
        html += """  </tbody>
</table>
</div>
"""
        return html
    else:
        html = """
## All Documented Competitors

<div style="overflow-x: auto; margin-bottom: 24px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff;">
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Brand</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Model & Generation</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Engineering Detail</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Rated Working Torque</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Source Tier</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Photo Status</th>
    </tr>
  </thead>
  <tbody>
"""
        rows_en = [
            ("Nuki", "Smart Lock 3.0 / 3.0 Pro (Gen 3)", "/en/competitors-nuki-3", "≥ 1.2 N·m", "Official Material", "Schematic Diagram"),
            ("Nuki", "Smart Lock 4.0 Pro (Gen 4)", "/en/competitors-nuki-4-pro", "≥ 1.2 N·m (Stall 1.5)", "Official Material", "Schematic Diagram"),
            ("Nuki", "Smart Lock Ultra (Gen 5)", "/en/competitors-nuki-smart-lock-ultra", "≥ 1.8 N·m", "Secondary Reference", "Schematic Diagram"),
            ("Tedee", "Tedee PRO (Gen 2)", "/en/competitors-tedee-pro", "2.0 N·m (Spec) / 1.2-1.5 N·m (Blog)", "Official / Secondary", "Schematic Diagram"),
            ("Tedee", "Tedee GO (Gen 3)", "/en/competitors-tedee-go", "≥ 1.6 N·m", "Official Material", "Schematic Diagram"),
            ("Tedee", "Tedee GO2 (Gen 4)", "/en/competitors-tedee-go2", "≥ 1.6 N·m", "Official Material", "Schematic Diagram"),
            ("LOQED", "Touch Smart Lock (Gen 1)", "/en/competitors-loqed-touch", "≥ 2.0 N·m", "Official Material", "Schematic Diagram"),
            ("SwitchBot", "Lock Pro (Gen 2)", "/en/competitors-switchbot-lock-pro", "≥ 1.6 N·m", "Official Material", "Schematic Diagram"),
            ("Danalock", "Danalock V3 (Gen 3)", "/en/competitors-danalock-v3", "≥ 1.5 N·m", "Secondary Reference", "Schematic Diagram"),
            ("Yale", "Linus L2 (Gen 2)", "/en/competitors-yale-linus-l2", "≥ 1.6 N·m", "Official Material", "Schematic Diagram"),
            ("August", "Wi-Fi Smart Lock (Gen 4)", "/en/competitors-august-wifi", "Unacquired", "Unacquired", "Schematic Diagram"),
            ("Level", "Level Bolt (Gen 1)", "/en/competitors-level-bolt", "Unacquired", "Unacquired", "Schematic Diagram"),
        ]
        for brand, model, link, torque, src, img in rows_en:
            badge_bg = "#f0fdf4" if "Official" in src else ("#fefce8" if "Secondary" in src else "#f1f5f9")
            badge_color = "#166534" if "Official" in src else ("#854d0e" if "Secondary" in src else "#475569")
            html += f"""    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">{brand}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">{model}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="{link}" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">{torque}</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: {badge_bg}; color: {badge_color}; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">{src}</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">{img}</span></td>
    </tr>\n"""
        html += """  </tbody>
</table>
</div>
"""
        return html

zh_table = generate_table(True)
en_table = generate_table(False)

for path, tbl in [("content/pages/zh/competitors.md", zh_table), ("content/pages/en/competitors.md", en_table)]:
    with open(path, "r", encoding="utf-8") as f:
        c = f.read()
    if "全部竞品工程清单" not in c and "All Documented Competitors" not in c:
        # replace "四大标杆" / "全球四大" with "8 大主流品牌 12 款产品"
        c = c.replace("全球四大标杆后装智能锁（Nuki, Tedee, Danalock, Yale）", "全球 8 大主流品牌共 12 款标杆后装智能锁")
        c = c.replace("四大标杆", "主流标杆")
        c = c.replace("four leading smart lock brands", "8 leading smart lock brands covering 12 models")
        target_split = "\n## "
        parts = c.split(target_split, 1)
        if len(parts) == 2:
            new_c = parts[0] + "\n" + tbl + "\n## " + parts[1]
        else:
            new_c = c + "\n" + tbl
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_c)
        print("Updated competitors overview page:", path)
