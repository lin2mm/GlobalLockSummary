with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us find where site-map or #design-pipeline is handled in rewriteNav
idx = code.find("if (item.href.includes('site-map.html') || item.href.includes('site-map'))")
if idx == -1:
    idx = code.find("design-pipeline")
print("Found navigation match at:", idx)
print(code[idx-50:idx+250])

# We ensure the label is dynamically formatted as "设计路径 (7步)"
old_piece = """label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;"""

new_piece = """label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;"""

