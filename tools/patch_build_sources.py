with open('build.mjs') as f:
    c = f.read()

# 1. Register sources pages
old_reg = "for (const s of standardsDoc.standards) register(lang, `standards/${s.id}.html`);"
new_reg = """for (const s of standardsDoc.standards) register(lang, `standards/${s.id}.html`);
    const sourcesDoc = existsSync(join(CONTENT, 'catalog', 'sources.json')) ? JSON.parse(readFileSync(join(CONTENT, 'catalog', 'sources.json'), 'utf8')) : [];
    for (const srcItem of sourcesDoc) register(lang, `sources/${srcItem.id}.html`);"""

if old_reg in c:
    c = c.replace(old_reg, new_reg)
    print("Replaced register")

# 2. Add source page rendering loop
src_gen_code = """
    // Generated pages: sources (<source_id>)
    const sourcesDoc = existsSync(join(CONTENT, 'catalog', 'sources.json')) ? JSON.parse(readFileSync(join(CONTENT, 'catalog', 'sources.json'), 'utf8')) : [];
    for (const srcItem of sourcesDoc) {
      const srcTitle = srcItem.title[lang] || srcItem.title.en || srcItem.id;
      const srcSummary = (srcItem.summary && (srcItem.summary[lang] || srcItem.summary.en)) || '';
      const srcPublisher = srcItem.publisher || 'Official Body';
      const srcDate = srcItem.date || '';
      const srcTier = srcItem.tier || 'A';
      const srcUrl = srcItem.external_url || '#';

      const tierBadge = `<span style="display: inline-block; padding: 2px 8px; border-radius: 4px; font-weight: 700; font-size: 0.75rem; background: ${srcTier === 'A' ? '#dcfce7; color: #166534;' : (srcTier === 'B' ? '#e0f2fe; color: #0369a1;' : (srcTier === 'C' ? '#f1f5f9; color: #475569;' : (srcTier === 'D' ? '#fef3c7; color: #b45309;' : '#fee2e2; color: #991b1b;')))}">Tier ${srcTier}</span>`;

      const bodyHtml = `
<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/${lang}/sources-confidence" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; ${lang === 'zh' ? '返回数据来源与可信度分级体系' : 'Back to Sources & Confidence Framework'}
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">${escapeHtml(srcItem.id)} &middot; SOURCE-CARD</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Authoritative Literature Source &middot; 来源卡
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.65rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">${escapeHtml(srcTitle)}</h1>
  <div style="display: flex; gap: 12px; align-items: center; margin-top: 10px; font-size: 0.82rem; color: #cbd5e1;">
    <span><b>${lang === 'zh' ? '颁布方 / 出版机构:' : 'Publisher:'}</b> ${escapeHtml(srcPublisher)}</span>
    <span>&middot;</span>
    <span><b>${lang === 'zh' ? '发布时间 / 版本:' : 'Date / Version:'}</b> ${escapeHtml(srcDate)}</span>
    <span>&middot;</span>
    <span>${tierBadge}</span>
  </div>
</div>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 24px; margin-bottom: 24px;">
  <h2 style="margin-top: 0; font-size: 1.2rem; color: #0f172a;">${lang === 'zh' ? '核心复述与工程摘要' : 'Core Summary & Engineering Scope'}</h2>
  <p style="font-size: 0.92rem; color: #334155; line-height: 1.7;">
    ${escapeHtml(srcSummary)}
  </p>
  <div style="margin-top: 20px; padding: 14px 18px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px;">
    <div style="font-size: 0.84rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">${lang === 'zh' ? '官方权威原文与出处链接' : 'Official Citation & External Reference'}:</div>
    <a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" style="font-size: 0.84rem; color: #2563eb; text-decoration: underline; word-break: break-all;">${escapeHtml(srcUrl)} &nearr;</a>
    <div style="margin-top: 6px; font-size: 0.75rem; color: #64748b;">${lang === 'zh' ? '本站遵守版权规范，不复制存储第三方标准大段原文，仅提供合法出处与核心技术参数索引。' : 'In compliance with copyright standards, full third-party texts are not reproduced. Only legitimate references and key parameters are indexed.'}</div>
  </div>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  ${lang === 'zh' ? '关联导航：' : 'Related: '} <a href="/${lang}/design-guide" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '改装设计参考指南' : 'Retrofit Design Guide'}</a> &middot; <a href="/${lang}/retrofit-index" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '改装设计全景索引树' : 'Retrofit Master Index'}</a> &middot; <a href="/${lang}/sources-confidence" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '数据可信度分级体系' : 'Data Confidence Framework'}</a>
</div>
`;

      emitPage({
        lang, slug: `sources/${srcItem.id}.html`,
        title: `${srcTitle} (Source Card)`,
        description: srcSummary.slice(0, 200),
        bodyHtml,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '来源' : 'Sources', href: hrefFor(lang, 'sources-confidence.html') }, { label: srcItem.id }],
        headings: [{ level: 2, text: lang === 'zh' ? '核心复述与工程摘要' : 'Core Summary & Engineering Scope', id: 'summary' }],
      });
      searchIndex.push({
        lang, title: `${srcItem.id}: ${srcTitle}`,
        description: srcSummary,
        url: hrefFor(lang, `sources/${srcItem.id}.html`), kind: 'standard',
        text: `${srcPublisher} ${srcSummary}`,
      });
    }
"""

old_target = "for (const std of standardsDoc.standards) {"
if old_target in c:
    c = c.replace(old_target, src_gen_code + "\n    for (const std of standardsDoc.standards) {")
    print("Replaced standard loop with source generator")

# 3. Copy facts.json to _site/data/facts.json
old_copy = "const retrofitIndexSrc = join(CONTENT, 'catalog', 'retrofit-index.json');"
new_copy = """const factsSrc = join(CONTENT, 'catalog', 'facts.json');
  const factsDst = join(OUT, 'data', 'facts.json');
  if (existsSync(factsSrc)) {
    mkdirSync(join(OUT, 'data'), { recursive: true });
    writeFileSync(factsDst, readFileSync(factsSrc));
  }
  const retrofitIndexSrc = join(CONTENT, 'catalog', 'retrofit-index.json');"""

if old_copy in c:
    c = c.replace(old_copy, new_copy)
    print("Replaced facts copy")

# 4. Add facts.json mirror to llms.txt
old_llms = "L.push('- [Retrofit Master Index JSON Mirror](/data/retrofit-index.json): 9-branch engineering taxonomy, confidence tags, and links');"
new_llms = """L.push('- [Retrofit Master Index JSON Mirror](/data/retrofit-index.json): 9-branch engineering taxonomy, confidence tags, and links');
    L.push('- [Facts Catalog JSON Mirror](/data/facts.json): Granular hardware specifications, torque benchmarks, and source citations');"""

if old_llms in c:
    c = c.replace(old_llms, new_llms)
    print("Replaced llms")

with open('build.mjs', 'w') as f:
    f.write(c)

print("build.mjs updated successfully!")
