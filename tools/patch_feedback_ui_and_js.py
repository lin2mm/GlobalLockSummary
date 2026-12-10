with open("src/layout.mjs", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update privacyNote in src/layout.mjs
old_privacy = "${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据在数据库中保留 180 天后自动脱敏轮换；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Data is retained for 180 days before automated rotation. Third-party forms are processed by the respective provider.'}"
new_privacy = "${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据保留期限待定；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Retention period to be determined. Third-party forms are processed by the respective provider.'}"

if old_privacy in text:
    text = text.replace(old_privacy, new_privacy)
    print("Reverted privacy note to 待定 in src/layout.mjs")

# 2. In layout.mjs, hide copy button by default: style="display: none; ..."
old_copy_btn = '<button type="button" data-feedback-copy style="padding: 7px 12px; font-size: 0.82rem; background: #fff; color: #475569; border: 1px solid #cbd5e1; border-radius: 4px; cursor: pointer; white-space: nowrap;">'
new_copy_btn = '<button type="button" data-feedback-copy style="display: none; padding: 7px 12px; font-size: 0.82rem; background: #fff; color: #475569; border: 1px solid #cbd5e1; border-radius: 4px; cursor: pointer; white-space: nowrap;">'

if old_copy_btn in text:
    text = text.replace(old_copy_btn, new_copy_btn)
    print("Hidden copy button by default in src/layout.mjs")

with open("src/layout.mjs", "w", encoding="utf-8") as f:
    f.write(text)

# 3. In assets/js/feedback.js, show copy button ONLY when submission fails (Q10)
with open("assets/js/feedback.js", "r", encoding="utf-8") as f:
    js = f.read()

# On failure: show copyBtn
old_fail_block = """            if (status) {
              var failMsg = isZh
                ? '接口暂未启用，请使用复制或表单链接'
                : 'API not enabled. Please use Copy or form link';
              status.textContent = failMsg;
              status.className = 'feedback__status feedback__status--err';
              status.style.color = '#dc2626';
            }"""

new_fail_block = """            if (status) {
              var failMsg = isZh
                ? '接口暂未启用，请使用复制或表单链接'
                : 'API not enabled. Please use Copy or form link';
              status.textContent = failMsg;
              status.className = 'feedback__status feedback__status--err';
              status.style.color = '#dc2626';
            }
            if (copyBtn) copyBtn.style.display = 'inline-block';"""

js = js.replace(old_fail_block, new_fail_block)

old_catch_block = """          if (status) {
            var failMsg = isZh
              ? '接口暂未启用，请使用复制或表单链接'
              : 'API not enabled. Please use Copy or form link';
            status.textContent = failMsg;
            status.className = 'feedback__status feedback__status--err';
            status.style.color = '#dc2626';
          }"""

new_catch_block = """          if (status) {
            var failMsg = isZh
              ? '接口暂未启用，请使用复制或表单链接'
              : 'API not enabled. Please use Copy or form link';
            status.textContent = failMsg;
            status.className = 'feedback__status feedback__status--err';
            status.style.color = '#dc2626';
          }
          if (copyBtn) copyBtn.style.display = 'inline-block';"""

js = js.replace(old_catch_block, new_catch_block)

# Clean success message: do NOT show internal status like "已记录入库，通知未配置"
old_succ = "if (data.notified === false) { succMsg += ' (' + (isZh ? '已记录入库，通知未配置' : 'Stored in DB, notification pending') + ')'; }"
new_succ = "// Internal notify status not exposed to visitors"
js = js.replace(old_succ, new_succ)

with open("assets/js/feedback.js", "w", encoding="utf-8") as f:
    f.write(js)

print("Updated assets/js/feedback.js successfully!")
