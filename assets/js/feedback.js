/* Per-page engineer feedback:
 * 1. Supports direct in-site submission without GitHub via /api/feedback (Cloudflare Pages Functions).
 * 2. Only shows success when ok: true AND stored: true (no fake success).
 * 3. Gracefully falls back to local clipboard copy and external forms.
 * 4. Never exposes API keys, webhooks, or secrets in client code.
 */
(function () {
  'use strict';

  function issueUrl(issuesUrl, title, pagePath, category, message, contact) {
    var body = [
      'Page: ' + pagePath,
      'Category: ' + category,
      contact ? ('Contact: ' + contact) : '',
      '',
      message,
    ].filter(Boolean).join('\n');
    return issuesUrl.replace(/\/$/, '') + '/new?title=' + encodeURIComponent(title) + '&body=' + encodeURIComponent(body);
  }

  function reportText(title, pagePath, category, message, contact) {
    return [
      title,
      'Page: ' + pagePath,
      'Category: ' + category,
      contact ? ('Contact: ' + contact) : '',
      '',
      message,
    ].filter(Boolean).join('\n');
  }

  function init(root) {
    var i18n;
    try { i18n = JSON.parse(root.getAttribute('data-i18n') || '{}'); } catch (_) { i18n = {}; }
    var categories = i18n.categories || {};
    var select = root.querySelector('[data-feedback-category]');
    var textarea = root.querySelector('[data-feedback-message]');
    var contactInput = root.querySelector('[data-feedback-contact]');
    var hpInput = root.querySelector('[data-feedback-hp]');
    var submitBtn = root.querySelector('[data-feedback-submit]');
    var copyBtn = root.querySelector('[data-feedback-copy]');
    var issue = root.querySelector('[data-feedback-issue]');
    var status = root.querySelector('[data-feedback-status]');
    var pageTitle = root.getAttribute('data-page-title') || (typeof document !== 'undefined' ? document.title : '');
    var pagePath = root.getAttribute('data-page-path') || (typeof location !== 'undefined' ? location.pathname : '');
    var issuesUrl = root.getAttribute('data-issues-url') || '';
    var isZh = (typeof document !== 'undefined' && document.documentElement && document.documentElement.lang === 'zh');

    // Populate category dropdown if present
    if (select && select.children && select.children.length === 0) {
      Object.keys(categories).forEach(function (key) {
        var option = document.createElement('option');
        option.value = key;
        option.textContent = categories[key];
        select.appendChild(option);
      });
    }

    function values() {
      var category = (select && select.value) || Object.keys(categories)[0] || 'other';
      var message = (textarea && textarea.value ? textarea.value.trim() : '');
      var contact = (contactInput && contactInput.value ? contactInput.value.trim() : '');
      var hp = (hpInput && hpInput.value ? hpInput.value.trim() : '');
      return { category: category, message: message, contact: contact, hp: hp };
    }

    function update() {
      var vals = values();
      if (issue) {
        issue.href = issueUrl(
          issuesUrl,
          pageTitle + ' — ' + (categories[vals.category] || vals.category),
          pagePath,
          categories[vals.category] || vals.category,
          vals.message,
          vals.contact
        );
      }
    }

    if (select && select.addEventListener) select.addEventListener('change', update);
    if (textarea && textarea.addEventListener) textarea.addEventListener('input', update);
    if (contactInput && contactInput.addEventListener) contactInput.addEventListener('input', update);

    // In-site direct submission
    if (submitBtn) {
      submitBtn.addEventListener('click', function () {
        var vals = values();
        if (!vals.message || vals.message.length < 3) {
          if (status) {
            status.textContent = i18n.tooShort || (isZh ? '请至少输入3个字' : 'Please enter at least 3 characters');
            status.className = 'feedback__status feedback__status--err';
            status.style.color = '#dc2626';
          }
          if (textarea && textarea.focus) textarea.focus();
          return;
        }

        submitBtn.disabled = true;
        if (status) {
          status.textContent = i18n.submitting || (isZh ? '正在提交...' : 'Submitting...');
          status.className = 'feedback__status';
          status.style.color = '#0284c7';
        }

        var payload = {
          category: categories[vals.category] || vals.category,
          message: vals.message,
          contact: vals.contact,
          pageTitle: pageTitle,
          pagePath: pagePath,
          website: vals.hp,
          lang: isZh ? 'zh' : 'en'
        };

        if (typeof window !== 'undefined' && window.turnstile && window.turnstileToken) {
          payload.turnstileToken = window.turnstileToken;
        }

        fetch('/api/feedback', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        })
        .then(function (res) {
          return res.json().then(function (data) {
            return { okHttp: res.ok, status: res.status, data: data };
          });
        })
        .then(function (result) {
          submitBtn.disabled = false;
          var data = result.data || {};
          // Rule: Only ok: true AND stored: true is considered genuine success
          if (data.ok && data.stored) {
            if (status) {
              var succMsg = isZh ? '提交成功！工单号：' : 'Submitted successfully! Ticket: ';
              status.textContent = succMsg + (data.ticket || '');
              status.className = 'feedback__status feedback__status--ok';
              status.style.color = '#16a34a';
            }
            if (textarea) textarea.value = '';
            update();
          } else {
            var errCode = data.error || (data.stored === false ? 'not_stored' : ('HTTP_' + result.status));
            if (status) {
              var failMsg = isZh
                ? ('站内接口暂未启用或失败 [' + errCode + ']，请使用“复制反馈”或下方表单链接')
                : ('API not enabled or failed [' + errCode + ']. Please use "Copy" or form below');
              status.textContent = failMsg;
              status.className = 'feedback__status feedback__status--err';
              status.style.color = '#dc2626';
            }
          }
        })
        .catch(function (err) {
          submitBtn.disabled = false;
          if (status) {
            var failMsg = isZh
              ? '站内接口未响应，请使用“复制反馈”或下方表单链接'
              : 'API unavailable. Please use "Copy" or form link below';
            status.textContent = failMsg;
            status.className = 'feedback__status feedback__status--err';
            status.style.color = '#dc2626';
          }
        });
      });
    }

    // Local copy to clipboard
    if (copyBtn) {
      copyBtn.addEventListener('click', function () {
        var vals = values();
        var text = reportText(
          pageTitle,
          pagePath,
          categories[vals.category] || vals.category,
          vals.message,
          vals.contact
        );
        var done = function () {
          if (status) {
            status.textContent = isZh ? '已复制到剪贴板' : 'Copied to clipboard';
            status.className = 'feedback__status feedback__status--ok';
            status.style.color = '#16a34a';
          }
        };
        if (typeof navigator !== 'undefined' && navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done);
        } else if (typeof document !== 'undefined') {
          var input = document.createElement('textarea');
          input.value = text;
          document.body.appendChild(input);
          input.select();
          document.execCommand('copy');
          input.remove();
          done();
        }
      });
    }

    update();
  }

  if (typeof window !== 'undefined') {
    window.GlobalLockFeedback = { issueUrl: issueUrl, reportText: reportText, init: init };
    if (typeof document !== 'undefined') {
      document.addEventListener('DOMContentLoaded', function () {
        document.querySelectorAll('[data-feedback]').forEach(init);
      });
    }
  }
}());
