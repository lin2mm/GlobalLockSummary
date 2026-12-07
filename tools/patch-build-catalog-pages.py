with open('build.mjs') as f:
    code = f.read()

# 1. Add extra pages to catalog.json
target_catalog = """  write('data/catalog.json', JSON.stringify({
    generated: BUILD_DATE,
    license: site.license,
    source: BASE_URL,
    terms,
    lockFamilies: families,
    retrofitArchitectures: architecturesDoc.architectures,
    standards: standardsDoc.standards,
    devices: devicesDoc.devices,
    decisionTree,
    indigenousGuides,
    japanEngravings,
    adaptersBom,
    drillingTemplates,
    bestsellerLocks,
    fieldIssues,
  }, null, 2));"""

repl_catalog = """  write('data/catalog.json', JSON.stringify({
    generated: BUILD_DATE,
    license: site.license,
    source: BASE_URL,
    terms,
    lockFamilies: families,
    retrofitArchitectures: architecturesDoc.architectures,
    standards: standardsDoc.standards,
    devices: devicesDoc.devices,
    decisionTree,
    indigenousGuides,
    japanEngravings,
    adaptersBom,
    drillingTemplates,
    bestsellerLocks,
    fieldIssues,
    pagesIndex: pagesMeta.map(p => ({
      lang: p.lang,
      slug: p.slug,
      path: p.path,
      canonical: p.canonical,
      url: `${BASE_URL}/${p.path}`
    })),
  }, null, 2));"""

# 2. Add euro-locks-overview to llms.txt
target_llms = """  L.push(lang === 'zh' ? '## 识别与测量' : '## Identify and measure');
  const entryLabels = {
    'identify.html': lang === 'zh' ? '识别向导' : 'Identify',
    'measure.html': lang === 'zh' ? '测量' : 'Measure',
    'photo.html': lang === 'zh' ? '拍照量尺寸' : 'Photo measuring',
  };
  for (const slug of ['identify.html', 'measure.html', 'photo.html']) {
    if (existsFor(lang, slug)) L.push(`- [${entryLabels[slug]}](/${urlFor(lang, slug)}): ${lang === 'zh' ? '引导式识别与测量清单' : 'guided identification and the measurement checklist'}`);
  }"""

repl_llms = """  L.push(lang === 'zh' ? '## 识别与测量' : '## Identify and measure');
  const entryLabels = {
    'identify.html': lang === 'zh' ? '识别向导' : 'Identify',
    'measure.html': lang === 'zh' ? '测量' : 'Measure',
    'photo.html': lang === 'zh' ? '拍照量尺寸' : 'Photo measuring',
    'euro-locks-overview.html': lang === 'zh' ? '欧洲锁型统计与图片总览' : 'European Locks Overview & Statistics',
  };
  for (const slug of ['identify.html', 'measure.html', 'photo.html', 'euro-locks-overview.html']) {
    if (existsFor(lang, slug)) L.push(`- [${entryLabels[slug]}](/${urlFor(lang, slug)}): ${lang === 'zh' ? '欧洲锁型实拍图谱、1:1 剖面图与尺寸兼容矩阵' : 'European lock catalog, proportional schematics and compatibility matrix'}`);
  }"""

if target_catalog in code and target_llms in code:
    code = code.replace(target_catalog, repl_catalog, 1)
    code = code.replace(target_llms, repl_llms, 1)
    with open('build.mjs', 'w') as f:
        f.write(code)
    print("Successfully patched catalog.json pagesIndex and llms.txt entry into build.mjs")
else:
    print(f"Target matches: catalog={target_catalog in code}, llms={target_llms in code}")
