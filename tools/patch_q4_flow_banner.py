with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

# Replace the 3-step banner with the 4-step banner: 0 先看竞品 -> 1 认锁 -> 2 量尺寸 -> 3 算扭矩
target_zh = """        <a href="/zh/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>"""

replacement_zh = """        <a href="/zh/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. 先看竞品 (4大品牌) →
        </a>
        <a href="/zh/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>"""

target_en = """        <a href="/en/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify (3 Types + 1 Exclusion) &rarr;
        </a>"""

replacement_en = """        <a href="/en/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. Competitors (4 Brands) &rarr;
        </a>
        <a href="/en/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify (3 Types + 1 Exclusion) &rarr;
        </a>"""

if target_zh in c and target_en in c:
    c = c.replace(target_zh, replacement_zh, 1)
    c = c.replace(target_en, replacement_en, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs updated with 4-step engineer flow banner!")
else:
    print("target not found in build.mjs")

