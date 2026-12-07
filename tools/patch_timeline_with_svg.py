for lang in ['zh', 'en']:
    p = f'content/pages/{lang}/competitors-timeline.md'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    
    target = '```\n【欧标及全球后装主流演进】' if lang == 'zh' else '```\n[Euro Profile & Global Retrofit Evolution]'
    img_html = f'''<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px; text-align: center;">
  <img src="/assets/img/competitors/timeline-roadmap.{lang}.svg" alt="{'全球主流智能锁品牌代际时间线' if lang == 'zh' else 'Global Premier Smart Lock Brand Iteration Timeline'}" style="max-width: 100%; height: auto;"/>
</div>\n\n'''

    if 'timeline-roadmap' not in c:
        idx = c.find('## ' + ('品牌代际演进图谱' if lang == 'zh' else 'Brand Iteration Roadmap'))
        if idx != -1:
            idx_sub = c.find('\n\n', idx)
            c = c[:idx_sub+2] + img_html + c[idx_sub+2:]
            with open(p, 'w', encoding='utf-8') as f:
                f.write(c)
            print(f"Patched SVG roadmap into {p}")

