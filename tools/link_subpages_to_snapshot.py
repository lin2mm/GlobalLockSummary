import glob

for f in glob.glob('content/pages/**/competitors-*.md', recursive=True):
    if 'timeline' in f:
        continue
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    is_zh = '/zh/' in f
    link_html = f'''<div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 10px 14px; margin-bottom: 20px; font-size: 0.84rem;">
  {'📊 查阅 2022 年横向对比历史数据（含尺寸对比图、锁芯兼容矩阵与续航条形图）：' if is_zh else '📊 View 2022 Cross-Benchmark Historical Snapshot (Dimensions, Compatibility Matrix, Battery Life):'}
  <a href="/{'zh' if is_zh else 'en'}/competitors#tedee-2022-snapshot" style="color: #2563eb; text-decoration: underline; font-weight: 600; margin-left: 6px;">
    {'查看 2022 竞品横向对比快照 →' if is_zh else 'View 2022 Benchmark Snapshot &rarr;'}
  </a>
</div>

'''
    if 'tedee-2022-snapshot' not in c:
        idx = c.find('<h2')
        if idx != -1:
            c = c[:idx] + link_html + c[idx:]
            with open(f, 'w', encoding='utf-8') as fp:
                fp.write(c)
            print(f"Added snapshot banner to {f}")

