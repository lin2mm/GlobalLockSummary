import json, re

# Read content/catalog/gallery.json to see how gallery cards are rendered
with open('build.mjs', 'r', encoding='utf-8') as f:
    build_code = f.read()

# 1. Update lockIndexBody(lang) to output Picture Card View by default and note that table is moved to /<lang>/locks/table
# Also emit /locks/table.html in build.mjs

new_lock_index_body = """
function lockIndexBody(lang) {
  const isZh = lang === 'zh';
  const intro = `<div class="locks-portal-header" style="margin-bottom: 24px;">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 16px;">
      <nav class="view-switch" style="display: inline-flex; background: #e2e8f0; padding: 3px; border-radius: 8px;">
        <a href="/${lang}/locks/" class="view-switch__btn is-active" aria-current="page" style="padding: 6px 14px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; text-decoration: none; background: #0f172a; color: #ffffff;">${isZh ? '🖼️ 图片卡视图' : '🖼️ Picture Cards'}</a>
        <a href="/${lang}/locks/table" class="view-switch__btn" style="padding: 6px 14px; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; color: #475569;">${isZh ? '📊 表格速查' : '📊 Table View'}</a>
      </nav>
      <div style="font-size: 0.82rem; color: #64748b; background: #f8fafc; padding: 6px 12px; border: 1px dashed #cbd5e1; border-radius: 6px;">
        ℹ️ ${isZh ? '原表格已移至表格速查视图' : 'Original parameter matrix moved to Table View'}
      </div>
    </div>
    <p style="color: #475569; font-size: 0.95rem; margin: 0 0 16px;">
      ${escapeHtml(isZh ? '收录全球 75 款主流门锁实拍样件与结构剖析，支持按大区、锁型与标准快速筛选。' : 'Catalog of 75 mechanical door locks with field photos and assembly diagrams.')}
    </p>
    <div class="locks-filter-bar" style="background: #f1f5f9; padding: 12px 16px; border-radius: 8px; border: 1px solid #e2e8f0; display: flex; flex-wrap: wrap; gap: 10px; align-items: center;">
      <span style="font-size: 0.82rem; font-weight: 700; color: #0f172a;">${isZh ? '快捷筛选:' : 'Filter:'}</span>
      <button class="filter-pill" data-filter="all" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #0f172a; color: #fff; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '全部 (75)' : 'All (75)'}</button>
      <button class="filter-pill" data-filter="na" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">🇺🇸 北美 (14)</button>
      <button class="filter-pill" data-filter="europe5" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">🇪🇺 欧陆 (16)</button>
      <button class="filter-pill" data-filter="uk-anz" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">🇦🇺🇬🇧 澳英 (16)</button>
      <button class="filter-pill" data-filter="sea" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">🇸🇬 东南亚 (14)</button>
      <button class="filter-pill" data-filter="latam" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">🌎 拉美 (10)</button>
    </div>
  </div>`;

  // Read all gallery items
  const galleryPath = join(CONTENT, 'catalog', 'gallery.json');
  let cardsHtml = '';
  if (existsSync(galleryPath)) {
    const items = JSON.parse(readFileSync(galleryPath, 'utf8'));
    cardsHtml = `<div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin-top: 20px;">
      ${items.map(item => renderGalleryCard(item, lang)).join('\\n')}
    </div>`;
  }

  const headings = [{ level: 2, id: 'gallery', text: isZh ? '锁型实拍图谱' : 'Photo Gallery' }];
  return { html: `${intro}${cardsHtml}`, headings };
}

function lockTableBody(lang) {
  const isZh = lang === 'zh';
  const byRegion = new Map();
  for (const fam of families) {
    for (const region of fam.regions) {
      if (!byRegion.has(region)) byRegion.set(region, []);
      byRegion.get(region).push(fam);
    }
  }

  const intro = `<div class="locks-portal-header" style="margin-bottom: 24px;">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 16px;">
      <nav class="view-switch" style="display: inline-flex; background: #e2e8f0; padding: 3px; border-radius: 8px;">
        <a href="/${lang}/locks/" class="view-switch__btn" style="padding: 6px 14px; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; color: #475569;">${isZh ? '🖼️ 图片卡视图' : '🖼️ Picture Cards'}</a>
        <a href="/${lang}/locks/table" class="view-switch__btn is-active" aria-current="page" style="padding: 6px 14px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; text-decoration: none; background: #0f172a; color: #ffffff;">${isZh ? '📊 表格速查' : '📊 Table View'}</a>
      </nav>
      <div style="font-size: 0.82rem; color: #64748b;">
        <a href="/data/catalog.json" style="color: #2563eb; text-decoration: underline; font-weight: 600;">📥 ${isZh ? '导出 JSON / CSV 数据' : 'Export JSON / CSV'}</a>
      </div>
    </div>
    <p style="color: #475569; font-size: 0.95rem; margin: 0 0 16px;">
      ${escapeHtml(isZh ? '全球机械门锁锁族参数速查矩阵：结构、必测物理公差与标准。' : 'Mechanical door lock families comparison table: anatomy, tolerances and standards.')}
    </p>
  </div>`;

  const table = `<div class="table-wrap" style="overflow-x: auto; -webkit-overflow-scrolling: touch;"><table style="min-width: 680px;">
<thead><tr style="background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff);">
  <th style="position: sticky; left: 0; background: var(--th-bg, #0f172a); z-index: 2; padding: 10px 12px;">${isZh ? '锁族 (点击进入详情)' : 'Lock Family'}</th>
  <th style="padding: 10px 12px;">${isZh ? '常见地区' : 'Regions'}</th>
  <th style="padding: 10px 12px;">${t(terms.labels, 'status', lang)}</th>
  <th style="padding: 10px 12px;">${isZh ? '改造架构' : 'Retrofit'}</th>
</tr></thead>
<tbody>
${families.map((f) => `<tr>
  <td style="position: sticky; left: 0; background: #ffffff; font-weight: 700; border-right: 1px solid #e2e8f0;"><a href="${hrefFor(lang, 'locks/' + f.id)}" style="color: #0f172a; text-decoration: underline;">${escapeHtml(f.title[lang] || f.title.en)}</a></td>
  <td>${escapeHtml(f.regions.slice(0, 4).join(', '))}</td>
  <td>${statusBadge(f.status, lang)}</td>
  <td>${f.retrofit.architectures.length ? f.retrofit.architectures.map((a) => escapeHtml(t(terms.architecture, a, lang))).join(', ') : escapeHtml(isZh ? '无干净方案' : 'no clean path')}</td>
</tr>`).join('\\n')}
</tbody></table></div>`;

  const regionBlocks = [...byRegion.entries()].sort((a, b) => a[0].localeCompare(b[0])).map(([region, list]) => `
<section><h2 id="${slugify(region)}">${escapeHtml(region)}</h2><ul>${list.map((f) => `<li><a href="${hrefFor(lang, 'locks/' + f.id)}">${escapeHtml(f.title[lang] || f.title.en)}</a> — ${escapeHtml(f.summary[lang] || f.summary.en)}</li>`).join('')}</ul></section>`).join('\\n');

  const headings = [{ level: 2, id: 'all', text: isZh ? '全部锁族参数速查' : 'All lock families matrix' },
    ...[...byRegion.keys()].sort((a, b) => a.localeCompare(b)).map((r) => ({ level: 2, id: slugify(r), text: r }))];

  return { html: `${intro}<h2 id="all">${isZh ? '全部锁族参数速查' : 'All lock families matrix'}</h2>${table}${regionBlocks}`, headings };
}
"""

old_lock_index_idx = build_code.find('function lockIndexBody(')
old_lock_index_end = build_code.find('function getSampleCluster(', old_lock_index_idx)

build_code = build_code[:old_lock_index_idx] + new_lock_index_body + build_code[old_lock_index_end:]

# Now add emission of /locks/table.html
emit_idx = build_code.find("emitPage({\n      lang, slug: 'locks/index.html',")
table_emission = """    const lt = lockTableBody(lang);
    emitPage({
      lang, slug: 'locks/table.html',
      title: lang === 'zh' ? '锁型参数速查表' : 'Lock Families Table',
      description: lang === 'zh' ? '机械门锁锁族参数速查矩阵：结构、必测物理公差与标准。' : 'Mechanical door lock families comparison table.',
      bodyHtml: `<h1>${lang === 'zh' ? '锁型参数速查表' : 'Lock Families Table'}</h1>\\n${lt.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '锁型图库' : 'Lock Families', href: hrefFor(lang, 'locks/') }, { label: lang === 'zh' ? '表格速查' : 'Table' }],
      headings: lt.headings,
    });
"""

build_code = build_code[:emit_idx] + table_emission + build_code[emit_idx:]

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(build_code)

print('Updated build.mjs with Picture Card View & Table View')
