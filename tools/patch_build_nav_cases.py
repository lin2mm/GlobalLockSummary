with open('build.mjs', 'r', encoding='utf-8') as f:
    c = f.read()

# Make field-issues.html use casesCount in rewriteNav
target = """    } else if (item.href.includes('field-issues.html')) {
      // 避坑实录 (全动态 6)
      label = `${rawLabel} (${pitfallsCount})`;"""

replacement = """    } else if (item.href.includes('field-issues.html')) {
      // 现场实录 (整合工程实录与避坑案例)
      label = isZh ? `现场实录 (${casesCount})` : `Field Records (${casesCount})`;"""

if target in c:
    c = c.replace(target, replacement, 1)
    with open('build.mjs', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Patched field-issues count to casesCount!")
else:
    print("target not found")
