with open('build.mjs') as f:
    code = f.read()

# 1. Update button 3 link
old_btn3_zh = '<a href="/zh/euro-locks-overview" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">\n          3. 算扭矩 (动力基准) →\n        </a>'
new_btn3_zh = '<a href="/zh/design-guide#branch-3" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">\n          3. 算扭矩 (动力基准) →\n        </a>'

old_btn3_en = '<a href="/en/euro-locks-overview" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">\n          3. Calculate Torque (Benchmarks) &rarr;\n        </a>'
new_btn3_en = '<a href="/en/design-guide#branch-3" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">\n          3. Calculate Torque (Benchmarks) &rarr;\n        </a>'

if old_btn3_zh in code:
    code = code.replace(old_btn3_zh, new_btn3_zh)
    print("Replaced zh button 3")
if old_btn3_en in code:
    code = code.replace(old_btn3_en, new_btn3_en)
    print("Replaced en button 3")

# 2. In rewriteNav, remove '(75)' or count from Retrofit Index navigation link
old_part = "let rawLabel = item.label.replace(/\\s*\\([\\d\\w+%/ -]+\\)/g, '').trim();\n    let label = rawLabel;"
new_part = """let rawLabel = item.label.replace(/\\s*\\([\\d\\w+%/ -]+\\)/g, '').trim();
    if (item.href.includes('retrofit-index')) {
      return { ...item, label: rawLabel, href: item.href.startsWith('/') ? item.href : `/${item.href}` };
    }
    let label = rawLabel;"""

if old_part in code:
    code = code.replace(old_part, new_part)
    print("Replaced rewriteNav retrofit-index")

with open('build.mjs', 'w') as f:
    f.write(code)

print("Updated build.mjs successfully!")
