with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

idx1 = code.find("flowBanner = isZh ? `")
idx2 = code.find("`;", idx1 + 100)
idx3 = code.find("`;", idx2 + 2)
print("Found flowBanner between:", idx1, idx3)

replacement = """flowBanner = (() => {
    const lp = site.learningPath || [];
    const flowStepsHtml = lp.map(step => {
      const stepTitle = isZh ? step.titleZh : step.titleEn;
      const stepTarget = `/${lang}/${step.target}`;
      return `<a href="${stepTarget}" style="padding: 8px 12px; background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff); text-decoration: none; border-radius: var(--radius, 6px); font-size: 0.82rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
        ${step.step}. ${escapeHtml(stepTitle)} &rarr;
      </a>`;
    }).join('\\n        ');

    return `<div class="home-engineer-flow" style="background: var(--table-zebra-bg, #f8fafc); border: 1px solid var(--table-border, #cbd5e1); border-radius: var(--radius, 8px); padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: var(--th-bg, #0f172a); margin-bottom: 10px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;">
        <span style="display: flex; align-items: center; gap: 6px;">🚀 <strong>${isZh ? '智能门锁后装研发 7 步标准闭环路径：' : 'Smart Lock Retrofit 7-Step Design Flow:'}</strong></span>
        <a href="/${lang}/site-map.html" style="font-size: 0.82rem; color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图与索引树 →' : 'Site Map &amp; Index Tree &rarr;'}</a>
      </div>
      <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px;">
        ${flowStepsHtml}
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed var(--table-border, #cbd5e1); padding-top: 10px; align-items: center;">
        <span>🌳 <a href="/${lang}/site-map.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图 (可折叠索引树)' : 'Site Map &amp; Collapsible Tree'} →</a></span>
        <span>🔍 <a href="/${lang}/search.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '搜索工程规范与参数' : 'Search Specifications'} →</a></span>
        <span>📐 <a href="/${lang}/sources-confidence.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '来源可信度四档规范' : 'Source Confidence Standards'} →</a></span>
        <span>📦 <a href="/${lang}/extended-resources.html" style="color: #475569; font-weight: 600; text-decoration: underline;">${isZh ? '非欧扩展资料库' : 'Extended Regional Archive'} →</a></span>
      </div>
    </div>`;
  })()"""

code = code[:idx1] + replacement + code[idx3+2:]
with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)
print("Updated flowBanner in build.mjs successfully!")
