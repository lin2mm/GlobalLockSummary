with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "  // Copy or write data/standards.csv if exists"
addition = """  // Copy or write data/facts.csv if exists
  if (existsSync(join(ROOT, 'content/data/facts.csv'))) {
    write('data/facts.csv', readFileSync(join(ROOT, 'content/data/facts.csv'), 'utf8'));
  }

  // Copy or write data/standards.csv if exists"""

if target in c and 'data/facts.csv' not in c:
    c = c.replace(target, addition, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs updated with facts.csv handler!")
