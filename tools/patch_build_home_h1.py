with open('build.mjs') as f:
    code = f.read()

# Locate galleryFragment definition
old_code_start = 'function galleryFragment(lang) {'
idx = code.find(old_code_start)

old_return_block = '''  return `<div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      <div class="gallery-portal-grid">
        ${portalCards}
      </div>
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;'''

new_return_block = '''  const h1Title = isZh ? '全球机械门锁开放知识库与实物图谱' : 'Open Knowledge Base & Visual Gallery of World Mechanical Door Locks';
  const h1Subtitle = isZh
    ? '面向智能锁研发与改造工程师的全球机械门锁图谱：真实门上实拍样本、关键公差尺寸、改装死穴排雷与标准开孔规范。'
    : 'Visual engineering catalog of global mechanical door locks for smart lock retrofit designers: authentic door-mounted reference photos, critical tolerances, and field pitfalls.';

  const flowBanner = isZh ? `
    <div class="home-engineer-flow" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;">
        🚀 <span>我要设计后装智能锁：</span>
      </div>
      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/zh/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>
        <a href="/zh/measure" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          2. 量尺寸 (量5个数) →
        </a>
        <a href="/zh/euro-locks-overview" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          3. 算扭矩 (动力基准) →
        </a>
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed #cbd5e1; padding-top: 10px;">
        <span>🌳 全景索引：<a href="/zh/retrofit-index" style="color: #2563eb; font-weight: 600; text-decoration: underline;">改装设计全景索引树 (9大分支) →</a></span>
        <span>📐 数据可信度：<a href="/zh/sources-confidence" style="color: #2563eb; font-weight: 600; text-decoration: underline;">A/B/C/D/E 5级分级规范 →</a></span>
      </div>
    </div>` : `
    <div class="home-engineer-flow" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;">
        🚀 <span>Design a Retrofit Smart Lock:</span>
      </div>
      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/en/design-guide" style="padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify Lock (3 Types + 1 Exclusion) &rarr;
        </a>
        <a href="/en/measure" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          2. Measure 5 Dimensions &rarr;
        </a>
        <a href="/en/euro-locks-overview" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          3. Calculate Torque (Benchmarks) &rarr;
        </a>
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed #cbd5e1; padding-top: 10px;">
        <span>🌳 Architecture Tree: <a href="/en/retrofit-index" style="color: #2563eb; font-weight: 600; text-decoration: underline;">Retrofit Master Index (9 Branches) &rarr;</a></span>
        <span>📐 Data Confidence: <a href="/en/sources-confidence" style="color: #2563eb; font-weight: 600; text-decoration: underline;">5-Tier Framework &rarr;</a></span>
      </div>
    </div>`;

  return `<header class="home-hero" style="margin-bottom: 24px;">
    <h1 style="font-size: 1.85rem; font-weight: 800; color: #0f172a; margin: 0 0 10px; line-height: 1.25;">${h1Title}</h1>
    <p style="font-size: 0.95rem; color: #475569; margin: 0; line-height: 1.5; max-width: 860px;">${h1Subtitle}</p>
  </header>
  ${flowBanner}
  <div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      <div class="gallery-portal-grid">
        ${portalCards}
      </div>
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;'''

assert old_return_block in code, "old_return_block not found in build.mjs"
code = code.replace(old_return_block, new_return_block)

# Also let's update card rendering for under-covered regions (jp-kr, gcc, af-sa)
# In portalCards map:
old_card_body_tail = '''        <div class="gallery-portal-card__baseline" style="color: #0B1D47; font-weight: 600; font-size: 0.82rem; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-top: 5px; border-top: 1px dashed #e2e8f0;" title="${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}">
          <span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">${isZh ? '基准: ' : 'Baseline: '}</span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}
        </div>'''

new_card_body_tail = '''        <div class="gallery-portal-card__baseline" style="color: #0B1D47; font-weight: 600; font-size: 0.82rem; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-top: 5px; border-top: 1px dashed #e2e8f0;" title="${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}">
          <span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">${isZh ? '基准: ' : 'Baseline: '}</span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}
        </div>
        ${['jp-kr', 'gcc', 'af-sa'].includes(b.code) ? `
          <div style="margin-top: 6px; padding-top: 4px; border-top: 1px dotted #cbd5e1; font-size: 0.72rem; color: #b45309; display: flex; justify-content: space-between; align-items: center;">
            <span>${isZh ? '⚠️ 覆盖不足，欢迎补充' : 'Coverage limited, contributions welcome'}</span>
            <span style="text-decoration: underline; font-weight: 600;">${isZh ? '反馈 →' : 'Feedback &rarr;'}</span>
          </div>` : ''}'''

assert old_card_body_tail in code, "old_card_body_tail not found in build.mjs"
code = code.replace(old_card_body_tail, new_card_body_tail)

with open('build.mjs', 'w') as f:
    f.write(code)

print("Updated build.mjs for home H1, 3 flow buttons, and under-covered regional feedback hints.")
