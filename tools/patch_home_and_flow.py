import re

with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Update galleryFragment to use site.learningPath and clean flowBanner, subEn, <p><header>
old_gallery_snippet = '''  const flowBanner = isZh ? `
    <div class="home-engineer-flow" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;">
        🚀 <span>我要设计后装智能锁：</span>
      </div>
      <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px;">
        <a href="/zh/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. 先看竞品 (4大品牌) →
        </a>
        <a href="/zh/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. 认锁 (3类+1专项) →
        </a>
        <a href="/zh/measure" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          2. 量尺寸 (量5个数) →
        </a>
        <a href="/zh/design-guide#branch-3" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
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
        <a href="/en/competitors" style="padding: 8px 14px; background: #334155; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          0. Competitors (4 Brands) &rarr;
        </a>
        <a href="/en/design-guide" style="padding: 8px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          1. Identify Lock (3 Types + 1 Exclusion) &rarr;
        </a>
        <a href="/en/measure" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          2. Measure 5 Dimensions &rarr;
        </a>
        <a href="/en/design-guide#branch-3" style="padding: 8px 16px; background: #0891b2; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.84rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
          3. Calculate Torque (Benchmarks) &rarr;
        </a>
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed #cbd5e1; padding-top: 10px;">
        <span>🌳 Panorama Tree: <a href="/en/retrofit-index" style="color: #2563eb; font-weight: 600; text-decoration: underline;">Retrofit Master Index (9 Branches) &rarr;</a></span>
        <span>📐 Confidence Framework: <a href="/en/sources-confidence" style="color: #2563eb; font-weight: 600; text-decoration: underline;">A/B/C/D/E Standards &rarr;</a></span>
      </div>
    </div>`;'''

new_gallery_snippet = '''  // Generate 0-6 complete learning path steps dynamically from site.learningPath
  const lp = site.learningPath || [];
  const flowStepsHtml = lp.map(step => {
    const stepTitle = isZh ? step.titleZh : step.titleEn;
    const stepTarget = `/${lang}/${step.target}`;
    return `<a href="${stepTarget}" style="padding: 8px 12px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 6px; font-size: 0.82rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
      ${step.step}. ${escapeHtml(stepTitle)} &rarr;
    </a>`;
  }).join('\\n        ');

  const flowBanner = `
    <div class="home-engineer-flow" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin-bottom: 10px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;">
        <span style="display: flex; align-items: center; gap: 6px;">🚀 <strong>${isZh ? '智能门锁后装研发 7 步标准闭环路径：' : 'Smart Lock Retrofit 7-Step Design Flow:'}</strong></span>
        <a href="/${lang}/site-map.html" style="font-size: 0.82rem; color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图与索引树 &rarr;' : 'Site Map &amp; Index Tree &rarr;'}</a>
      </div>
      <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px;">
        ${flowStepsHtml}
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed #cbd5e1; padding-top: 10px; align-items: center;">
        <span>🌳 <a href="/${lang}/site-map.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图 (可折叠索引树)' : 'Site Map &amp; Collapsible Tree'} &rarr;</a></span>
        <span>🔍 <a href="/${lang}/search.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '搜索工程规范与参数' : 'Search Specifications'} &rarr;</a></span>
        <span>📐 <a href="/${lang}/sources-confidence.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '来源可信度四档规范' : 'Source Confidence Standards'} &rarr;</a></span>
        <span>📦 <a href="/${lang}/extended-resources.html" style="color: #475569; font-weight: 600; text-decoration: underline;">${isZh ? '非欧扩展资料库' : 'Extended Regional Archive'} &rarr;</a></span>
      </div>
    </div>`;'''

if old_gallery_snippet in code:
    code = code.replace(old_gallery_snippet, new_gallery_snippet)
    print("Replaced old flowBanner with dynamic 0-6 learningPath flowBanner")
else:
    print("WARNING: old_gallery_snippet not found directly!")

# 2. In galleryFragment portalCards: remove English subtitles (suben) in Chinese view and filter core vs extended
old_suben = "${b.titleEn ? `<div class=\"gallery-portal-card__suben\" style=\"font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;\" title=\"${escapeHtml(b.titleEn)}\">${escapeHtml(b.titleEn)}</div>` : ''}"
new_suben = "${(!isZh && b.titleEn) ? `<div class=\"gallery-portal-card__suben\" style=\"font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;\" title=\"${escapeHtml(b.titleEn)}\">${escapeHtml(b.titleEn)}</div>` : ''}"
if old_suben in code:
    code = code.replace(old_suben, new_suben)
    print("Removed English suben in Chinese portal cards")

# 3. Clean <p><header> issue in index page rendering
old_body_content = "const bodyHtmlContent = isHomePage ? html : (hasLeadingH1 ? html : `<h1>${formatBilingualHeading(title)}</h1>\\n${html}`);"
new_body_content = """// Ensure no invalid <p><header> nesting on home page
      let cleanHtml = html;
      if (isHomePage) {
        cleanHtml = cleanHtml.replace(/^<p>\\s*(<header[\\s\\S]*?<\\/header>)\\s*<\\/p>/i, '$1');
        cleanHtml = cleanHtml.replace(/^<p>\\s*(<header[\\s\\S]*?<\\/header>)/i, '$1');
      }
      const bodyHtmlContent = isHomePage ? cleanHtml : (hasLeadingH1 ? cleanHtml : `<h1>${formatBilingualHeading(title)}</h1>\\n${cleanHtml}`);"""

if old_body_content in code:
    code = code.replace(old_body_content, new_body_content)
    print("Replaced bodyHtmlContent to clean <p><header>")

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build.mjs successfully")
