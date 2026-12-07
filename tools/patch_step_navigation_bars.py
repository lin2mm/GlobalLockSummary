import os

steps = [
    ("competitors.md", 0, "看竞品 (8大品牌代际演进)", "Competitors (8 Brands)", None, "design-guide", "1. 认锁体 (3类锁型+排他红线)", "1. Identify Lock"),
    ("design-guide.md", 1, "认锁体 (3类锁型与排他红线)", "Identify Lock (3 Types & Red Lines)", "competitors", "dimension-reference", "2. 查尺寸 (安装包络与公差)", "2. Dimension Specs"),
    ("dimension-reference.md", 2, "查尺寸 (安装包络与公差)", "Dimension Specs", "design-guide", "torque-current-estimate", "3. 算扭矩与电流", "3. Torque & Current"),
    ("torque-current-estimate.md", 3, "算扭矩与电流", "Torque & Current", "dimension-reference", "state-sensing", "4. 配传感与门框", "4. State Sensing"),
    ("state-sensing.md", 4, "配传感与门框", "State Sensing", "torque-current-estimate", "drive-protection", "5. 保安全与合规", "5. Safety & Compliance"),
    ("drive-protection.md", 5, "保安全与合规", "Safety & Compliance", "state-sensing", "open-items", "6. 做验证与测试", "6. Verification"),
    ("open-items.md", 6, "做验证与测试", "Verification & Open Items", "drive-protection", None, None, None)
]

for fname, s_num, title_zh, title_en, prev_slug, next_slug, next_title_zh, next_title_en in steps:
    for lang in ['zh', 'en']:
        p = f'content/pages/{lang}/{fname}'
        with open(p, 'r', encoding='utf-8') as f:
            c = f.read()
        
        # Step header banner
        step_header = f'''<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">{'第 ' + str(s_num) + ' 步 / 共 7 步 (研发闭环流程)' if lang == 'zh' else 'Step ' + str(s_num) + ' of 7 (R&D Pipeline)'}</span>
  <a href="/{lang}/site-map" style="color: #cbd5e1; text-decoration: underline;">{'查看全站 7 步地图 →' if lang == 'zh' else 'View Full Pipeline &rarr;'}</a>
</div>

'''
        # Step footer nav
        prev_link = f'<a href="/{lang}/{prev_slug}" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; {"上一步" if lang == "zh" else "Previous Step"}</a>' if prev_slug else '<span></span>'
        next_link = f'<a href="/{lang}/{next_slug}" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">{"下一步: " + (next_title_zh if lang == "zh" else next_title_en)} &rarr;</a>' if next_slug else '<span></span>'
        
        step_footer = f'''\n\n<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  {prev_link}
  {next_link}
</div>
'''

        if 'step-nav-header' not in c:
            idx = c.find('</div>\n\n<div class="overview-header"')
            if idx != -1:
                c = c[:idx+8] + step_header + c[idx+8:]
            else:
                idx2 = c.find('</div>\n\n')
                if idx2 != -1:
                    c = c[:idx2+8] + step_header + c[idx2+8:]
                else:
                    c = step_header + c
                    
        if 'step-nav-footer' not in c:
            c += step_footer
            
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Added step navigation to {p}")

