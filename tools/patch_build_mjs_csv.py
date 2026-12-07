with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "  // Copy or write data/retrofit-index.txt if exists"
addition = """  // Copy or write data/catalog.csv if exists
  if (existsSync(join(ROOT, 'content/data/catalog.csv'))) {
    write('data/catalog.csv', readFileSync(join(ROOT, 'content/data/catalog.csv'), 'utf8'));
  }

  // Copy or write data/retrofit-index.txt if exists"""

if target in c and 'data/catalog.csv' not in c:
    c = c.replace(target, addition, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs updated with catalog.csv handler!")
else:
    print("Target already present or not found")
