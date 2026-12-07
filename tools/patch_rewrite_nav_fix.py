with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

old_piece = """    if (item.href.includes('site-map.html') || item.href.includes('site-map')) {
      label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;
    }"""

new_piece = """    if (item.href.includes('design-pipeline') || item.href.includes('site-map')) {
      label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;
    }"""

code = code.replace(old_piece, new_piece)
with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build.mjs rewriteNav condition!")
