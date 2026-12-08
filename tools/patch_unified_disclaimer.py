path = "src/layout.mjs"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

disclaimer_code = """
  // N5: Unified Engineering Disclaimer Banner for Key Research Pages
  const isKeyResearchPage = ['index.html', 'competitors.html', 'locks/index.html', 'locks/table.html', 'torque-current-estimate.html'].some(p => (path && path.includes(p)));
  const unifiedDisclaimer = isKeyResearchPage ? `
    <div class="wrap" style="margin: 10px auto 16px; padding: 10px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; font-size: 0.82rem; color: #334155; line-height: 1.5;">
      ${lang === 'zh'
        ? '⚖️ <strong>研发参考声明：</strong>本站为研发参考资料：未标注来源的数值为工程假设或待核，请以官方资料和自测为准；发现问题请使用页面的反馈入口。'
        : '⚖️ <strong>Engineering Reference Disclaimer:</strong> This portal provides R&D engineering reference data. Values without cited sources represent engineering hypotheses or pending verification; refer to official documentation and bench testing. Report discrepancies via the feedback widget.'}
    </div>` : '';
"""

if "N5: Unified Engineering Disclaimer Banner" not in c:
    c = c.replace("  const crumbs = ", disclaimer_code + "\n  const crumbs = ")
    c = c.replace('<main id="main" class="wrap page">', '<main id="main" class="wrap page">\n    ${unifiedDisclaimer}')
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Injected unified disclaimer into src/layout.mjs!")
else:
    print("Disclaimer already present in src/layout.mjs")
