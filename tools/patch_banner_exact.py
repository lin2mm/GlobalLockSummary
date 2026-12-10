with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

# Replace zh flow banner links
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

c = c.replace(target_zh, replacement_zh, 1)

# Check en flow banner
target_en = """      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/en/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify (3 Types + 1 Exclusion) &rarr;
        </a>"""

replacement_en = """      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/en/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. Competitors (4 Brands) &rarr;
        </a>
        <a href="/en/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify (3 Types + 1 Exclusion) &rarr;
        </a>"""

if target_en in c:
    c = c.replace(target_en, replacement_en, 1)

with open('build.mjs', 'w', encoding='utf-8') as fp:
    fp.write(c)

print("Patched 4-step banner in build.mjs!")
