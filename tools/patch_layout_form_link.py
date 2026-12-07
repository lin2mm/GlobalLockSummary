with open('src/layout.mjs') as f:
    c = f.read()

old_snippet = """  const formUrl = site.feedbackFormUrl || '';
  const externalFormBtn = formUrl
    ? `<a href="${esc(formUrl)}" target="_blank" rel="noopener noreferrer" style="padding: 7px 12px; font-size: 0.82rem; background: #f1f5f9; color: #1e293b; border: 1px solid #cbd5e1; border-radius: 4px; text-decoration: none; white-space: nowrap; font-weight: 500;">${isZh ? '在线填写需求表单 ↗' : 'Online Form ↗'}</a>`
    : '';"""

new_snippet = """  const formUrl = site.feedbackFormUrl || '';
  const externalFormBtn = `<a data-feedback-form-link href="${esc(formUrl || '#')}" target="_blank" rel="noopener noreferrer" style="display: ${formUrl ? 'inline-block' : 'none'}; padding: 7px 12px; font-size: 0.82rem; background: #f1f5f9; color: #1e293b; border: 1px solid #cbd5e1; border-radius: 4px; text-decoration: none; white-space: nowrap; font-weight: 500;">${isZh ? '备用需求表单 ↗' : 'Fallback Form ↗'}</a>`;"""

if old_snippet in c:
    c = c.replace(old_snippet, new_snippet)
    with open('src/layout.mjs', 'w') as f:
        f.write(c)
    print("src/layout.mjs updated with dynamic data-feedback-form-link!")
else:
    print("old_snippet not found, inspecting context...")
