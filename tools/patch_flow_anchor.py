with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Add id="design-pipeline" to home-engineer-flow
old_flow_div = '<div class="home-engineer-flow"'
new_flow_div = '<div id="design-pipeline" class="home-engineer-flow"'

if old_flow_div in code:
    code = code.replace(old_flow_div, new_flow_div)
    print("Added id='design-pipeline' to home-engineer-flow")

# Update rewriteNav so "设计路径" points to #design-pipeline on home, or /<lang>/#design-pipeline from other pages
old_nav_sitemap = "label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;"
new_nav_sitemap = """label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;"""

if old_nav_sitemap in code:
    code = code.replace(old_nav_sitemap, new_nav_sitemap)
    print("Updated navigation link for 设计路径 to point to /<lang>/#design-pipeline")

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated anchor and navigation in build.mjs")
