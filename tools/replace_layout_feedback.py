import os

path = 'src/layout.mjs'
with open(path) as f:
    lines = f.readlines()

start = None
end = None
for i, line in enumerate(lines):
    if 'const feedback = `<section class="feedback feedback--ultra-compact"' in line:
        start = i
    if start is not None and '</section>`;' in line:
        end = i + 1
        break

print(f"Replacing lines {start} to {end}")
new_block = [
    '  const feedback = `<section class="feedback feedback--ultra-compact" id="feedback" data-feedback data-page-title="${esc(title)}" data-page-path="${esc(path)}" data-i18n=\'${feedbackData}\'>\n',
    '    <div class="feedback__one-click-form" style="display: flex; gap: 8px; align-items: center; width: 100%; max-width: 960px; margin: 0 auto; flex-wrap: wrap;">\n',
    '      <span style="font-size: 0.82rem; font-weight: 700; color: #0B1D47; white-space: nowrap; display: flex; align-items: center; gap: 4px;">\n',
    '        💬 ${isZh ? \'工程师直通反馈\' : \'Feedback\'}:\n',
    '      </span>\n',
    '      <input type="text" data-feedback-message placeholder="${isZh ? \'写下锁型补充、尺寸纠错或建议（站内提交，自动附带页面链接）...\' : \'Type note or missing spec (in-site direct submit, page URL auto-attached)...\间}\n'.replace('间', ''),
    '        style="flex: 1; min-width: 220px; padding: 7px 12px; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.82rem; background: #fff;" />\n',
    '      <button type="button" data-feedback-submit style="padding: 7px 18px; font-size: 0.82rem; background: #0B1D47; color: #fff; border: 1px solid #0B1D47; border-radius: 4px; cursor: pointer; white-space: nowrap; font-weight: 600;">\n',
    '        ${isZh ? \'直接提交\' : \'Submit\'}\n',
    '      </button>\n',
    '      <button type="button" data-feedback-copy style="padding: 7px 12px; font-size: 0.82rem; background: #fff; color: #475569; border: 1px solid #cbd5e1; border-radius: 4px; cursor: pointer; white-space: nowrap;">\n',
    '        ${isZh ? \'复制反馈\' : \'Copy\'}\n',
    '      </button>\n',
    '      <span data-feedback-status style="font-size: 0.80rem; font-weight: 500;"></span>\n',
    '    </div>\n',
    '  </section>`;\n'
]

lines[start:end] = new_block
with open(path, 'w') as f:
    f.writelines(lines)
print("Updated src/layout.mjs successfully!")
