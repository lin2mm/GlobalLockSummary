with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# In rewriteNav, add dynamic count for site-map based on learningPath.length
old_block = """  return nav.map((item) => {
    let rawLabel = item.label.replace(/\\s*\\([\\d\\w+%/ -]+\\)/g, '').trim();
    let label = rawLabel;
    let subItems = null;

    if (item.href.includes('index.html') && !item.href.includes('retrofit-index') && !item.href.includes('indigenous') && !item.href.includes('data-hub')) {"""

new_block = """  const lpCount = (site.learningPath || []).length;
  return nav.map((item) => {
    let rawLabel = item.label.replace(/\\s*\\([\\d\\w+%/ -]+\\)/g, '').trim();
    let label = rawLabel;
    let subItems = null;

    if (item.href.includes('site-map.html') || item.href.includes('site-map')) {
      label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
    } else if (item.href.includes('index.html') && !item.href.includes('retrofit-index') && !item.href.includes('indigenous') && !item.href.includes('data-hub')) {"""

if old_block in code:
    code = code.replace(old_block, new_block)
    with open("build.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated rewriteNav in build.mjs with dynamic learningPath count!")
else:
    print("WARNING: old_block in rewriteNav not found!")
