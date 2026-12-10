with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "  // Copy or write data/catalog.csv if exists"
addition = """  // Copy or write data/standards.csv if exists
  if (existsSync(join(ROOT, 'content/data/standards.csv'))) {
    write('data/standards.csv', readFileSync(join(ROOT, 'content/data/standards.csv'), 'utf8'));
  }

  // Copy or write data/catalog.csv if exists"""

if target in c and 'data/standards.csv' not in c:
    c = c.replace(target, addition, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs updated with standards.csv handler!")
