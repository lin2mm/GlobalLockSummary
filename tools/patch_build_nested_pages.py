with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

# Replace the single-level readdirSync with a recursive scanner
target = """    for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const source = readFileSync(join(dir, file), 'utf8');
      const { data, body } = splitFrontMatter(source);
      const slug = data.slug || (file.replace(/\\.md$/, '') === 'index' ? 'index.html' : file.replace(/\\.md$/, '') + '.html');
      register(lang, slug);
    }"""

replacement = """    function walkPages(currentDir, baseRel = '') {
      for (const entry of readdirSync(currentDir, { withFileTypes: true })) {
        if (entry.isDirectory()) {
          walkPages(join(currentDir, entry.name), baseRel ? `${baseRel}/${entry.name}` : entry.name);
        } else if (entry.name.endsWith('.md')) {
          const fileRel = baseRel ? `${baseRel}/${entry.name}` : entry.name;
          const source = readFileSync(join(currentDir, entry.name), 'utf8');
          const { data } = splitFrontMatter(source);
          const slug = data.slug || (fileRel.replace(/\\.md$/, '') === 'index' ? 'index.html' : fileRel.replace(/\\.md$/, '') + '.html');
          register(lang, slug);
        }
      }
    }
    walkPages(dir);"""

c = c.replace(target, replacement, 1)

# Also check second pass in build.mjs:
target2 = """    for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const source = readFileSync(join(dir, file), 'utf8');"""

replacement2 = """    function renderPages(currentDir, baseRel = '') {
      for (const entry of readdirSync(currentDir, { withFileTypes: true })) {
        if (entry.isDirectory()) {
          renderPages(join(currentDir, entry.name), baseRel ? `${baseRel}/${entry.name}` : entry.name);
        } else if (entry.name.endsWith('.md')) {
          const fileRel = baseRel ? `${baseRel}/${entry.name}` : entry.name;
          const source = readFileSync(join(currentDir, entry.name), 'utf8');
          const { data, body } = splitFrontMatter(source);
          const title = data.title || site.name;
          const description = data.description || site.tagline[lang] || site.tagline.en;
          const slug = data.slug || (fileRel.replace(/\\.md$/, '') === 'index' ? 'index.html' : fileRel.replace(/\\.md$/, '') + '.html');
          const breadcrumbs = [
            { label: t(terms.labels, 'home', lang), href: dirUrl(lang, 'index.html') },
            { label: title, href: dirUrl(lang, slug) },
          ];
          const headings = [];
          const html = renderMarkdown(body, { lang, headings });
          emitPage({
            lang, slug, title, description,
            bodyHtml: html,
            breadcrumbs,
            headings,
          });
        }
      }
    }
    renderPages(dir);
    if (false) for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const source = readFileSync(join(dir, file), 'utf8');"""

c = c.replace(target2, replacement2, 1)

with open('build.mjs', 'w', encoding='utf-8') as fp:
    fp.write(c)

print("build.mjs successfully upgraded to recursively scan subdirectories!")
