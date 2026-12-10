with open('src/layout.mjs') as f:
    code = f.read()

start_marker = '  const isZh = lang === \'zh\';\n  const emailSubject = isZh ? `【GlobalLockSummary 工程师直接反馈】${esc(title)}` : `[GlobalLockSummary Engineering Feedback] ${esc(title)}`;\n  const inputFieldName = isZh ? \'反馈建议与纠错内容\' : \'feedback_message\';\n  const urlFieldName = isZh ? \'来源子页面直达链接 (Clickable URL)\' : \'source_page_url\';\n  const titleFieldName = isZh ? \'页面标题与层级\' : \'page_title_and_path\';\n\n  const feedback = `<section class="feedback feedback--ultra-compact" id="feedback"'

end_marker = '  </section>`;\n\n  const langLinks = alternates.map((alt) => {'

idx1 = code.find(start_marker)
idx2 = code.find(end_marker)

print(f"Indices: {idx1}, {idx2}")

replacement = '''  const isZh = lang === 'zh';
  const emailSubject = isZh ? `【GlobalLockSummary 工程师直接反馈】${esc(title)}` : `[GlobalLockSummary Engineering Feedback] ${esc(title)}`;
  const inputFieldName = isZh ? '反馈建议与纠错内容' : 'feedback_message';
  const urlFieldName = isZh ? '来源子页面直达链接 (Clickable URL)' : 'source_page_url';
  const titleFieldName = isZh ? '页面标题与层级' : 'page_title_and_path';

  const formUrl = site.feedbackFormUrl || '';
  const externalFormBtn = formUrl
    ? `<a href="${esc(formUrl)}" target="_blank" rel="noopener noreferrer" style="padding: 7px 12px; font-size: 0.82rem; background: #f1f5f9; color: #1e293b; border: 1px solid #cbd5e1; border-radius: 4px; text-decoration: none; white-space: nowrap; font-weight: 500;">${isZh ? '在线填写需求表单 ↗' : 'Online Form ↗'}</a>`
    : '';

  const privacyNote = `<div style="width: 100%; font-size: 0.72rem; color: #64748b; margin-top: 4px;">${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据保留期限待定；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Retention period pending. Third-party forms are processed by the respective provider.'}</div>`;

  const feedback = `<section class="feedback feedback--ultra-compact" id="feedback" data-feedback data-page-title="${esc(title)}" data-page-path="${esc(path)}" data-i18n='${feedbackData}'>
    <div class="feedback__one-click-form" style="display: flex; gap: 8px; align-items: center; width: 100%; max-width: 960px; margin: 0 auto; flex-wrap: wrap;">
      <span style="font-size: 0.82rem; font-weight: 700; color: #0B1D47; white-space: nowrap; display: flex; align-items: center; gap: 4px;">
        💬 ${isZh ? '工程师直通反馈' : 'Feedback'}:
      </span>
      <input type="text" data-feedback-hp style="display: none !important;" tabindex="-1" autocomplete="off" aria-hidden="true" />
      <input type="text" data-feedback-message placeholder="${isZh ? '写下锁型补充、尺寸纠错或建议（站内提交，自动附带页面链接）...' : 'Type note or missing spec (in-site direct submit, page URL auto-attached)...'}"
        style="flex: 1; min-width: 220px; padding: 7px 12px; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.82rem; background: #fff;" />
      <button type="button" data-feedback-submit style="padding: 7px 18px; font-size: 0.82rem; background: #0B1D47; color: #fff; border: 1px solid #0B1D47; border-radius: 4px; cursor: pointer; white-space: nowrap; font-weight: 600;">
        ${isZh ? '直接提交' : 'Submit'}
      </button>
      <button type="button" data-feedback-copy style="padding: 7px 12px; font-size: 0.82rem; background: #fff; color: #475569; border: 1px solid #cbd5e1; border-radius: 4px; cursor: pointer; white-space: nowrap;">
        ${isZh ? '复制反馈' : 'Copy'}
      </button>
      ${externalFormBtn}
      <span data-feedback-status style="font-size: 0.80rem; font-weight: 500;"></span>
      ${privacyNote}
    </div>
  </section>`;\n\n  const langLinks = alternates.map((alt) => {'''

code = code[:idx1] + replacement + code[idx2 + len(end_marker):]
with open('src/layout.mjs', 'w') as f:
    f.write(code)
print("Updated src/layout.mjs successfully!")
