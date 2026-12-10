with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "  L.push('- [catalog.json](/data/catalog.json): 全部锁族、标准、架构、设备的一份 JSON 文档');"
addition = """  L.push('- [catalog.json](/data/catalog.json): 全部锁族、标准、架构、设备的一份 JSON 文档');
  L.push('- [catalog.csv](/data/catalog.csv): 锁族图鉴核心元数据 CSV 导出');"""

if target in c and 'catalog.csv' not in c:
    c = c.replace(target, addition, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("Added catalog.csv to buildLlmsTxt in build.mjs!")
else:
    print("Already present or target not found")
