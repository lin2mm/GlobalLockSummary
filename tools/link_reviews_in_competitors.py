for lang in ['zh', 'en']:
    p = f'content/pages/{lang}/competitors.md'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    
    banner = f'''<div style="background: #f0fdf4; border: 1.5px solid #22c55e; border-radius: 8px; padding: 14px 18px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
  <div>
    <span style="font-weight: 700; color: #166534; font-size: 0.92rem;">{'📚 查阅全球后装智能锁外部评测与对比文献索引：' if lang == 'zh' else '📚 Explore Curated Global Smart Lock External Reviews & Benchmark Index:'}</span>
    <span style="font-size: 0.82rem; color: #475569;">{'收录 15 篇海内外独立评测、权威机构认证与厂商自述文献' if lang == 'zh' else '15 verified independent teardowns, lab audits, and vendor technical posts'}</span>
  </div>
  <a href="/{lang}/competitor-reviews" style="padding: 6px 14px; background: #16a34a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 700;">
    {'查看外部文献索引 →' if lang == 'zh' else 'View Reviews Index &rarr;'}
  </a>
</div>

'''
    if '/competitor-reviews' not in c:
        idx = c.find('<div style="background: #eff6ff;')
        if idx != -1:
            c = c[:idx] + banner + c[idx:]
            with open(p, 'w', encoding='utf-8') as f:
                f.write(c)
            print(f"Added reviews banner to {p}")

