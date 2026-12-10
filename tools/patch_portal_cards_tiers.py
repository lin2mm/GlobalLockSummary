with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us inspect how blocks are rendered in galleryFragment
idx = code.find("const portalCards = blocks.map((b, idx) => {")
idx2 = code.find("}).join('\\n');", idx)
print("Found portalCards mapping from", idx, "to", idx2)

old_portal_mapping = code[idx:idx2+14]

new_portal_mapping = """const coreCodes = ['europe5', 'na', 'uk-anz'];
  const coreBlocks = blocks.filter(b => coreCodes.includes(b.code));
  const extBlocks = blocks.filter(b => !coreCodes.includes(b.code));

  const renderCard = (b, idx) => {
    const categoryUrl = `/${urlFor(lang, `categories/${b.code}.html`)}`;
    const idxBadge = idx + 1;
    const isCoreTier1 = coreCodes.includes(b.code);
    const cardClass = isCoreTier1 ? 'gallery-portal-card gallery-portal-card--core' : 'gallery-portal-card gallery-portal-card--secondary';
    const tierBadge = isCoreTier1 ? (isZh ? '<span class="portal-tier-pill portal-tier-pill--core">★ 核心加装基准</span>' : '<span class="portal-tier-pill portal-tier-pill--core">★ CORE BASELINE</span>') : '';
    return `<a class="${cardClass}" href="${categoryUrl}" data-portal-target="${escapeHtml(b.code)}" target="_blank" rel="noopener noreferrer">
      ${tierBadge}
      <div class="gallery-portal-card__media" style="position: relative; overflow: hidden; background: var(--table-zebra-bg, #f8fafc);">
        <img class="gallery-portal-card__img" src="${escapeHtml(b.hero.image)}" alt="${escapeHtml(b.title)}" loading="lazy" width="360" height="230" />
        <span class="gallery-portal-card__keyhint" title="${isZh ? '按数字键直达' : 'Press key'}">[${idxBadge}]</span>
      </div>
      <div class="gallery-portal-card__body">
        <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 6px; margin-bottom: 3px;">
          <h2 class="gallery-portal-card__name" style="margin: 0; font-size: 1.05rem; font-weight: 800; color: var(--th-bg, #0f172a); line-height: 1.3;">${escapeHtml(b.title)}</h2>
          <span style="font-size: 0.70rem; color: #64748b; font-weight: 700; white-space: nowrap; background: #f1f5f9; padding: 2px 6px; border-radius: 4px; border: 1px solid var(--table-border, #e2e8f0);">${b.items.length} ${isZh ? '款' : 'models'}</span>
        </div>
        ${!isZh && b.titleEn ? `<div class="gallery-portal-card__suben" style="font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="${escapeHtml(b.titleEn)}">${escapeHtml(b.titleEn)}</div>` : ''}
        <div class="gallery-portal-card__baseline" style="color: #0B1D47; font-weight: 600; font-size: 0.82rem; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-top: 5px; border-top: 1px dashed var(--table-border, #e2e8f0);" title="${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}">
          <span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">${isZh ? '基准: ' : 'Baseline: '}</span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}
        </div>
        ${['jp-kr', 'gcc', 'af-sa'].includes(b.code) ? `
          <div style="margin-top: 6px; padding-top: 4px; border-top: 1px dotted var(--table-border, #cbd5e1); font-size: 0.72rem; color: #b45309; display: flex; justify-content: space-between; align-items: center;">
            <span>${isZh ? '⚠️ 覆盖不足，欢迎补充' : 'Coverage limited, contributions welcome'}</span>
            <span style="text-decoration: underline; font-weight: 600;">${isZh ? '反馈 →' : 'Feedback &rarr;'}</span>
          </div>` : ''}
      </div>
    </a>`;
  };

  const coreCardsHtml = coreBlocks.map((b, i) => renderCard(b, i)).join('\\n');
  const extCardsHtml = extBlocks.map((b, i) => renderCard(b, coreBlocks.length + i)).join('\\n');

  const portalCards = `
    <div style="margin-bottom: 16px;">
      <div style="font-size: 0.94rem; font-weight: 700; color: var(--th-bg, #0f172a); margin-bottom: 12px; display: flex; align-items: center; justify-content: space-between;">
        <span>★ ${isZh ? '核心后装研发基准板块 (欧洲为主)' : 'Core Retrofit Baseline Divisions'}</span>
        <span style="font-size: 0.78rem; font-weight: normal; color: #64748b;">${isZh ? '重点覆盖欧标槽型、北美插销死锁与澳英多点联动' : 'Focusing on Euro DIN, North America Deadbolt, and ANZ/UK'}</span>
      </div>
      <div class="gallery-portal-grid">
        ${coreCardsHtml}
      </div>
    </div>

    <details class="extended-regions-details" style="margin-top: 24px; background: var(--table-zebra-bg, #f8fafc); border: 1px solid var(--table-border, #cbd5e1); border-radius: var(--radius, 8px); padding: 14px 18px;">
      <summary style="font-size: 0.92rem; font-weight: 700; color: var(--th-bg, #0f172a); cursor: pointer; display: flex; align-items: center; justify-content: space-between; user-select: none;">
        <span>🌐 ${isZh ? '更多地区 (扩展资料与非欧锁具库)' : 'Extended Geographic Divisions (Non-European Archive)'}</span>
        <span style="font-size: 0.8rem; font-weight: normal; color: #2563eb;">${isZh ? '点击展开/收起日韩、东南亚、海湾、拉美、南亚 5 大板块' : 'Click to expand/collapse 5 regional divisions'}</span>
      </summary>
      <div style="margin-top: 16px;" class="gallery-portal-grid">
        ${extCardsHtml}
      </div>
      <div style="margin-top: 14px; padding-top: 10px; border-top: 1px dashed var(--table-border, #cbd5e1); font-size: 0.82rem; text-align: right;">
        <a href="/${lang}/extended-resources.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '进入扩展资料库独立总览页 →' : 'View Extended Regional Archive Hub &rarr;'}</a>
      </div>
    </details>`;"""

code = code.replace(old_portal_mapping, new_portal_mapping)
with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build.mjs with Q7 folding details for extended divisions!")
