with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "  write('data/search-index.json', JSON.stringify(searchIndex));"
addition = """  write('data/search-index.json', JSON.stringify(searchIndex));

  // Copy or write data/retrofit-index.txt if exists
  if (existsSync(join(ROOT, 'content/data/retrofit-index.txt'))) {
    write('data/retrofit-index.txt', readFileSync(join(ROOT, 'content/data/retrofit-index.txt'), 'utf8'));
  }
"""

if target in c:
    c = c.replace(target, addition, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs patched successfully!")
else:
    print("target not found in build.mjs")
