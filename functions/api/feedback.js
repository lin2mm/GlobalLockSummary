/**
 * Cloudflare Pages Function: /api/feedback
 * Receives engineer feedback directly inside the site.
 *
 * Rules:
 * - Returns { ok, ticket?, stored, notified, error? }
 * - If neither env.DB nor notification webhook is configured -> ok: false, error: "not_configured", HTTP 503
 * - Honeypot check: 'website' field must be empty; if filled, return ok: true (silent drop), stored: false, notified: false
 * - Turnstile check: if env.TURNSTILE_SECRET is set, verify 'cf-turnstile-response' / token. If invalid -> ok: false, error: "turnstile_failed", HTTP 400
 * - D1 insert: if env.DB is bound, execute INSERT. If D1 fails -> ok: false, error: "storage_error", HTTP 500
 * - Webhook: if env.FEEDBACK_WEBHOOK_URL is set, send notification. If webhook fails -> ok: true (if stored), notified: false
 * - Never log message or contact to console. Never leak secrets.
 */

export async function onRequestPost(context) {
  const { request, env } = context;

  try {
    const contentType = request.headers.get('content-type') || '';
    if (!contentType.includes('application/json')) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'invalid_content_type' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    const body = await request.json();
    
    // Honeypot check
    const honeypot = String(body.website || body.hp || '').trim();
    if (honeypot) {
      // Silently accept bots without saving
      return new Response(JSON.stringify({ ok: true, stored: false, notified: false, ticket: 'GLS-BOT-IGNORED' }), {
        status: 200,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    // Turnstile check if secret configured
    if (env && env.TURNSTILE_SECRET) {
      const turnstileToken = body.turnstileToken || body['cf-turnstile-response'] || '';
      if (!turnstileToken) {
        return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'turnstile_missing' }), {
          status: 400,
          headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        });
      }
      try {
        const remoteIp = request.headers.get('cf-connecting-ip') || '';
        const formData = new FormData();
        formData.append('secret', env.TURNSTILE_SECRET);
        formData.append('response', turnstileToken);
        if (remoteIp) formData.append('remoteip', remoteIp);

        const verifyRes = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
          method: 'POST',
          body: formData,
        });
        const outcome = await verifyRes.json();
        if (!outcome.success) {
          return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'turnstile_failed' }), {
            status: 400,
            headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
          });
        }
      } catch (tsErr) {
        console.error('Turnstile verification error:', tsErr.message || tsErr);
        return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'turnstile_service_error' }), {
          status: 500,
          headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        });
      }
    } else {
      // Turnstile secret not configured - skip check
    }

    const category = String(body.category || 'other').slice(0, 50);
    const message = String(body.message || '').trim();
    const pagePath = String(body.pagePath || body.page || '').slice(0, 200);
    const pageTitle = String(body.pageTitle || '').slice(0, 200);
    const contact = String(body.contact || '').trim().slice(0, 100);
    const lang = String(body.lang || (pagePath.startsWith('/en') ? 'en' : 'zh')).slice(0, 10);
    const ua = (request.headers.get('user-agent') || '').slice(0, 250);

    if (!message || message.length < 3) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'message_too_short' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    if (message.length > 2000) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'message_too_long' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    const hasDB = Boolean(env && env.DB);
    const hasWebhook = Boolean(env && env.FEEDBACK_WEBHOOK_URL);

    // Rule: If neither DB nor Webhook configured -> ok: false, error: "not_configured", HTTP 503
    if (!hasDB && !hasWebhook) {
      console.error('Feedback API error: Neither env.DB nor env.FEEDBACK_WEBHOOK_URL is configured in Pages environment.');
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'not_configured' }), {
        status: 503,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    const ticket = 'GLS-' + Date.now().toString(36).toUpperCase() + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
    const timestamp = new Date().toISOString();

    let stored = false;
    let notified = false;
    let notifyStatus = 'none';

    // 1. Webhook delivery first or concurrently to determine notify_status
    if (hasWebhook) {
      try {
        const textPayload = `【GlobalLockSummary 工程师反馈】\n编号: ${ticket}\n类型: ${category}\n页面: ${pagePath} (${pageTitle})\n联系方式: ${contact || '未提供'}\n内容:\n${message}\n时间: ${timestamp}`;
        let webhookBody = { text: textPayload };
        if (env.FEEDBACK_WEBHOOK_URL.includes('feishu.cn') || env.FEEDBACK_WEBHOOK_URL.includes('larksuite.com')) {
          webhookBody = { msg_type: 'text', content: { text: textPayload } };
        } else if (env.FEEDBACK_WEBHOOK_URL.includes('dingtalk.com') || env.FEEDBACK_WEBHOOK_URL.includes('qyapi.weixin.qq.com')) {
          webhookBody = { msgtype: 'text', text: { content: textPayload } };
        }

        const hookRes = await fetch(env.FEEDBACK_WEBHOOK_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(webhookBody),
        });
        if (hookRes.ok) {
          notified = true;
          notifyStatus = 'delivered';
        } else {
          notifyStatus = 'failed_' + hookRes.status;
          console.error('Webhook notification rejected with status:', hookRes.status);
        }
      } catch (hookErr) {
        notifyStatus = 'error';
        console.error('Webhook notification error:', hookErr.message || hookErr);
      }
    }

    // 2. D1 storage
    if (hasDB) {
      try {
        await env.DB.prepare(
          `INSERT INTO feedback (ticket, created_at, lang, page, category, message, contact, status, notify_status, ua)
           VALUES (?, ?, ?, ?, ?, ?, ?, 'new', ?, ?)`
        ).bind(ticket, timestamp, lang, pagePath, category, message, contact, notifyStatus, ua).run();
        stored = true;
      } catch (dbErr) {
        console.error('D1 execution failed:', dbErr.message || dbErr);
        // If DB failed, return ok: false, error: 'storage_error'
        return new Response(JSON.stringify({ ok: false, ticket, stored: false, notified, error: 'storage_error' }), {
          status: 500,
          headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        });
      }
    }

    // Success response
    return new Response(JSON.stringify({
      ok: true,
      ticket,
      stored,
      notified
    }), {
      status: 200,
      headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
    });
  } catch (err) {
    console.error('Feedback request unhandled exception:', err.message || err);
    return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'server_error' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
    });
  }
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    },
  });
}
