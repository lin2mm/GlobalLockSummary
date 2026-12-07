with open('build.mjs', 'r', encoding='utf-8') as f:
    code = f.read()

target = "  if (existsSync(join(ROOT, 'public'))) cpSync(join(ROOT, 'public'), OUT, { recursive: true });"
replacement = """  if (existsSync(join(ROOT, 'public'))) cpSync(join(ROOT, 'public'), OUT, { recursive: true });

  // Copy content/data/pages to _site/data/pages for machine-readable JSON mirrors
  const pagesDataSrc = join(CONTENT, 'data', 'pages');
  const pagesDataDst = join(OUT, 'data', 'pages');
  if (existsSync(pagesDataSrc)) {
    mkdirSync(pagesDataDst, { recursive: true });
    for (const f of readdirSync(pagesDataSrc)) {
      writeFileSync(join(pagesDataDst, f), readFileSync(join(pagesDataSrc, f)));
    }
  }"""

if target in code:
    code = code.replace(target, replacement)
    with open('build.mjs', 'w', encoding='utf-8') as f:
        f.write(code)
    print("Added data/pages copy logic to build.mjs")
else:
    print("Target line not found!")
