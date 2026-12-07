with open('build.mjs', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update write('sitemap.xml', ...):
# Use clean pretty URLs in sitemap.xml!
old_sitemap = """write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${pagesMeta.map(({ lang, slug, path }) => {
    const otherLang = lang === 'en' ? 'zh' : 'en';
    const alt = existsFor(otherLang, slug)
      ? `\\n    <xhtml:link rel="alternate" hreflang="${otherLang}" href="${BASE_URL}/${urlFor(otherLang, slug)}"/>`
      : '';
    return `  <url>\\n    <loc>${BASE_URL}/${path}</loc>${alt}\\n    <lastmod>${BUILD_DATE}</lastmod>\\n  </url>`;
  }).join('\\n')}
</urlset>
`);"""

new_sitemap = """write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${pagesMeta.map(({ lang, slug, path }) => {
    const otherLang = lang === 'en' ? 'zh' : 'en';
    const cleanLoc = toPrettyUrl(`${BASE_URL}/${path}`);
    const alt = existsFor(otherLang, slug)
      ? `\\n    <xhtml:link rel="alternate" hreflang="${otherLang}" href="${toPrettyUrl(`${BASE_URL}/${urlFor(otherLang, slug)}`)}"/>`
      : '';
    return `  <url>\\n    <loc>${cleanLoc}</loc>${alt}\\n    <lastmod>${BUILD_DATE}</lastmod>\\n  </url>`;
  }).join('\\n')}
</urlset>
`);"""

if old_sitemap in code:
    code = code.replace(old_sitemap, new_sitemap)
    print("Replaced sitemap.xml writer with clean URLs")
else:
    print("WARNING: old_sitemap not matched exactly!")

# 2. Add toPrettyUrl helper function:
helper_code = """function toPrettyUrl(str) {
  if (!str) return str;
  return str.replace(/(\\/|^)index\\.html$/, '$1').replace(/\\.html$/, '');
}
"""

code = helper_code + code

# 3. In emitPage, update canonical and hreflang to pretty URLs:
# In layout options:
# path: canonicalPath -> let's inspect emitPage:
old_emit = """    const alternates = LANGS
      .filter((l) => existsFor(l, slug))
      .map((l) => ({ lang: l, href: `/${dirUrl(l, slug)}`, path: dirUrl(l, slug) }));

    const html = layout({
      title: title.includes(site.name) ? title : `${title} · ${site.name}`,
      description,
      lang,
      path: canonicalPath,
      baseUrl: BASE_URL,
      site: { ...site, navigation: { [lang]: rewriteNav(site.navigation[lang], lang) } },
      body: bodyHtml,
      breadcrumbs,
      alternates: alternates.map((a) => ({ ...a, href: a.href })),
      jsonLdBlocks: jsonLd,
      extraHead,
      toc: buildToc(headings),
    });"""

new_emit = """    const alternates = LANGS
      .filter((l) => existsFor(l, slug))
      .map((l) => ({ lang: l, href: toPrettyUrl(`/${dirUrl(l, slug)}`), path: dirUrl(l, slug) }));

    const html = layout({
      title: title.includes(site.name) ? title : `${title} · ${site.name}`,
      description,
      lang,
      path: toPrettyUrl(canonicalPath),
      baseUrl: BASE_URL,
      site: { ...site, navigation: { [lang]: rewriteNav(site.navigation[lang], lang) } },
      body: bodyHtml,
      breadcrumbs,
      alternates: alternates.map((a) => ({ ...a, href: a.href })),
      jsonLdBlocks: jsonLd,
      extraHead,
      toc: buildToc(headings),
    });"""

if old_emit in code:
    code = code.replace(old_emit, new_emit)
    print("Updated emitPage with pretty canonical & alternates")
else:
    print("WARNING: old_emit not matched exactly!")

# 4. Copy content/data/pages to _site/data/pages and export in catalog.json:
old_copy = """  // Ensure public assets/templates are copied
  const templatesSrc = join(CONTENT, '..', 'assets', 'templates');"""

new_copy = """  // Ensure content/data/pages/ are copied to _site/data/pages/
  const pagesDataSrc = join(CONTENT, 'data', 'pages');
  const pagesDataDst = join(OUT, 'data', 'pages');
  if (existsSync(pagesDataSrc)) {
    mkdirSync(pagesDataDst, { recursive: true });
    for (const f of readdirSync(pagesDataSrc)) {
      writeFileSync(join(pagesDataDst, f), readFileSync(join(pagesDataSrc, f)));
    }
  }

  // Ensure public assets/templates are copied
  const templatesSrc = join(CONTENT, '..', 'assets', 'templates');"""

if old_copy in code:
    code = code.replace(old_copy, new_copy)
    print("Added data/pages copy logic")
else:
    print("WARNING: old_copy not matched")

# 5. In buildLlmsTxt, update entries:
old_llms_entries = """  const entryLabels = {
    'identify.html': lang === 'zh' ? '识别向导' : 'Identify',
    'measure.html': lang === 'zh' ? '测量' : 'Measure',
    'photo.html': lang === 'zh' ? '拍照量尺寸' : 'Photo measuring',
    'euro-locks-overview.html': lang === 'zh' ? '欧洲锁型统计与图片总览' : 'European Locks Overview & Statistics',
  };
  for (const slug of ['identify.html', 'measure.html', 'photo.html', 'euro-locks-overview.html']) {
    if (existsFor(lang, slug)) L.push(`- [${entryLabels[slug]}](/${urlFor(lang, slug)}): ${lang === 'zh' ? '欧洲锁型实拍图谱、1:1 剖面图与尺寸兼容矩阵' : 'European lock catalog, proportional schematics and compatibility matrix'}`);
  }"""

new_llms_entries = """  const entryLabels = {
    'identify.html': lang === 'zh' ? '识别向导' : 'Identify',
    'measure.html': lang === 'zh' ? '测量' : 'Measure',
    'photo.html': lang === 'zh' ? '拍照量尺寸' : 'Photo measuring',
    'euro-locks-overview.html': lang === 'zh' ? '欧洲锁型统计与图片总览' : 'European Locks Overview & Statistics',
    'euro-locks-catalog.html': lang === 'zh' ? '欧洲 22 款实物锁型实拍图谱' : 'European 22 Physical Lock Models Catalog',
    'tedee-2022-smart-locks-compared.html': lang === 'zh' ? 'Tedee 2022 智能锁对比整理' : 'Tedee 2022 Smart Locks Comparison Matrix',
  };
  for (const slug of ['identify.html', 'measure.html', 'photo.html', 'euro-locks-overview.html', 'euro-locks-catalog.html', 'tedee-2022-smart-locks-compared.html']) {
    if (existsFor(lang, slug)) {
      const prettyPath = toPrettyUrl(`/${urlFor(lang, slug)}`);
      L.push(`- [${entryLabels[slug]}](${prettyPath}): ${lang === 'zh' ? '欧洲锁型实拍图谱、1:1 剖面图与尺寸兼容矩阵' : 'European lock catalog, proportional schematics and compatibility matrix'}`);
    }
  }
  if (lang === 'zh') {
    L.push('- [欧洲锁型总览 JSON 数据镜像](/data/pages/euro-locks-overview.zh.json): 标题大纲、核心入口、设计矩阵、图片清单与来源规范');
  } else {
    L.push('- [European Locks Overview JSON Mirror](/data/pages/euro-locks-overview.en.json): Machine-readable outline, design matrix, images, and literature citations');
  }"""

if old_llms_entries in code:
    code = code.replace(old_llms_entries, new_llms_entries)
    print("Updated llms.txt entries with pretty URLs and JSON mirrors")
else:
    print("WARNING: old_llms_entries not matched")

# 6. In buildLlmsTxt, pretty-print all links:
# e.g. L.push(`- [改造架构对照](/${urlFor(lang, 'retrofit.html')}):
code = code.replace("L.push(`- [改造架构对照](/${urlFor(lang, 'retrofit.html')}):", "L.push(`- [改造架构对照](${toPrettyUrl(`/${urlFor(lang, 'retrofit.html')}`)}):")
code = code.replace("L.push(`- [${name}](/${urlFor(lang, `retrofit/${a.id}.html`)}):", "L.push(`- [${name}](${toPrettyUrl(`/${urlFor(lang, `retrofit/${a.id}.html`)}`)}):")
code = code.replace("L.push(`- [${name}](/${urlFor(lang, `locks/${f.id}.html`)}):", "L.push(`- [${name}](${toPrettyUrl(`/${urlFor(lang, `locks/${f.id}.html`)}`)}):")
code = code.replace("L.push(`- [${s.code}](/${urlFor(lang, `standards/${s.id}.html`)}):", "L.push(`- [${s.code}](${toPrettyUrl(`/${urlFor(lang, `standards/${s.id}.html`)}`)}):")
code = code.replace("[English](/en/index.html)", "[English](/en/)")
code = code.replace("`zh/index.html`", "`zh/`")

# 7. In pagesIndex emitted into data/catalog.json:
# clean URLs:
old_pages_index = """    pagesIndex: pagesMeta.map(p => ({
      lang: p.lang,
      slug: p.slug,
      path: p.path,
      canonical: p.canonical,
      url: `${BASE_URL}/${p.path}`
    })),"""

new_pages_index = """    pagesIndex: pagesMeta.map(p => ({
      lang: p.lang,
      slug: p.slug,
      path: p.path,
      canonical: toPrettyUrl(p.canonical),
      url: toPrettyUrl(`${BASE_URL}/${p.path}`)
    })),"""

if old_pages_index in code:
    code = code.replace(old_pages_index, new_pages_index)
    print("Updated pagesIndex in catalog.json to pretty URLs")
else:
    print("WARNING: old_pages_index not matched")

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(code)

print("Saved updated build.mjs")
