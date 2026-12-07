with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

idx1 = code.find("flowStepsHtml = lp.map(step => {")
idx2 = code.find("}).join('\\n        ');", idx1)
print("Found flowStepsHtml between:", idx1, idx2)

old_flow_steps = code[idx1:idx2+22]

new_flow_steps = """flowStepsHtml = lp.map(step => {
      // Correct property mapping from content/site.json learningPath:
      // step.title is { zh: "...", en: "..." }, or step.shortTitle
      const rawTitle = (typeof step.title === 'object' ? (step.title[lang] || step.title.zh || step.title.en) : step.title) || '';
      // Strip leading number like "0. " because step.step will be prepended
      const cleanTitle = rawTitle.replace(/^\\d+\\.\\s*/, '').trim();
      const slug = step.slug ? step.slug.replace(/\\.html$/, '') : 'site-map';
      const stepTarget = `/${lang}/${slug}.html`;
      return `<a href="${stepTarget}" style="padding: 8px 12px; background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff); text-decoration: none; border-radius: var(--radius, 6px); font-size: 0.82rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
        ${step.step}. ${escapeHtml(cleanTitle)} &rarr;
      </a>`;
    }).join('\\n        ');"""

code = code.replace(old_flow_steps, new_flow_steps)

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated flowStepsHtml in build.mjs with exact object property mapping!")
