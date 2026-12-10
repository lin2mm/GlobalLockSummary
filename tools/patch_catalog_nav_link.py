with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us find where "锁型图库" is rewritten in rewriteNav
idx = code.find("label = `${rawLabel} (${totalLocks})`")
print("Found lock catalog label rewrite at:", idx)

# Change item.href from index.html (home itself) to /locks/index.html (independent catalog hub)
old_catalog_nav = """    } else if (item.href.includes('index.html') && !item.href.includes('retrofit-index') && !item.href.includes('indigenous') && !item.href.includes('data-hub')) {
      // 锁型总览 (全动态 74)
      label = `${rawLabel} (${totalLocks})`;"""

new_catalog_nav = """    } else if (item.href.includes('index.html') && !item.href.includes('retrofit-index') && !item.href.includes('indigenous') && !item.href.includes('data-hub')) {
      // 锁型总览 (全动态读取，指向独立图库页 /<lang>/locks/index.html)
      label = `${rawLabel} (${totalLocks})`;
      item.href = `/${lang}/locks/index.html`;"""

code = code.replace(old_catalog_nav, new_catalog_nav)
with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated lock catalog nav item to point to /<lang>/locks/index.html!")
