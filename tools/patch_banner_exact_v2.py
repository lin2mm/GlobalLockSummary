with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target_zh = """      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/zh/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>"""

replacement_zh = """      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/zh/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. 先看竞品 (4大品牌) →
        </a>
        <a href="/zh/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>"""

if target_zh in c:
    c = c.replace(target_zh, replacement_zh, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs patched successfully with 4-step banner!")
else:
    print("target_zh not found, checking flowBanner...")
    idx = c.find('flowBanner')
    print(c[idx:idx+400])
