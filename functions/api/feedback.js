/**
 * Cloudflare Pages Function: /api/feedback
 * Receives engineer feedback directly inside the site.
 *
 * Unified Error Code & Status Contract:
 * - not_configured: Neither env.DB nor env.FEEDBACK_WEBHOOK_URL is bound (HTTP 503)
 * - missing_fields: Required field 'message' is missing or < 3 chars (HTTP 400)
 * - turnstile_failed: Turnstile secret is configured but token verification failed (HTTP 403)
 * - storage_failed: D1 database query execution failed (HTTP 500)
 * - notify_failed: Webhook failed (HTTP 200, but warning notified: false, notify_status: failed_xxx)
 *
 * Honeypot:
 * - 'website' or 'hp' field filled -> silently dropped with HTTP 200 (stored: false, notified: false)
 *
 * Never logs sensitive message/contact info to server console.
 */

export async function onRequestPost(context) {
  const { request, env } = context;

  try {
    const contentType = request.headers.get('content-type') || '';
    if (!contentType.includes('application/json')) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'missing_fields' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    const body = await request.json();

    // 1. Honeypot check: Silent drop
    const honeypot = String(body.website || body.hp || '').trim();
    if (honeypot) {
      return new Response(JSON.stringify({ ok: true, stored: false, notified: false, ticket: 'GLS-BOT-DROP' }), {
        status: 200,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    // 2. Validate environment configuration
    const hasDB = Boolean(env && env.DB);
    const hasWebhook = Boolean(env && env.FEEDBACK_WEBHOOK_URL);

    if (!hasDB && !hasWebhook) {
      console.error('Feedback API error: Neither env.DB nor env.FEEDBACK_WEBHOOK_URL is configured in Pages environment.');
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'not_configured' }), {
        status: 503,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    // 3. Validate required fields
    const message = String(body.message || '').trim();
    if (!message || message.length < 3) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'missing_fields' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    if (message.length > 2000) {
      return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'missing_fields' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
      });
    }

    // 4. Turnstile verification (if secret configured)
    if (env && env.TURNSTILE_SECRET) {
      const turnstileToken = body.turnstileToken || body['cf-turnstile-response'] || '';
      if (!turnstileToken) {
        return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'turnstile_failed' }), {
          status: 403,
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
            status: 403,
            headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
          });
        }
      } catch (tsErr) {
        console.error('Turnstile verification network error:', tsErr.message || tsErr);
        return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'turnstile_failed' }), {
          status: 403,
          headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        });
      }
    }

    const category = String(body.category || 'other').slice(0, 50);
    const pagePath = String(body.pagePath || body.page || '').slice(0, 200);
    const pageTitle = String(body.pageTitle || '').slice(0, 200);
    const contact = String(body.contact || '').trim().slice(0, 100);
    const lang = String(body.lang || (pagePath.startsWith('/en') ? 'en' : 'zh')).slice(0, 10);
    const ua = (request.headers.get('user-agent') || '').slice(0, 250);

    const ticket = 'GLS-' + Date.now().toString(36).toUpperCase() + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
    const timestamp = new Date().toISOString();

    let stored = false;
    let notified = false;
    let notifyStatus = 'none';

    // 5. Send Webhook notification (if configured)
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

    // 6. D1 insertion (if bound)
    if (hasDB) {
      try {
        await env.DB.prepare(
          `INSERT INTO feedback (ticket, created_at, lang, page, category, message, contact, status, notify_status, ua)
           VALUES (?, ?, ?, ?, ?, ?, ?, 'new', ?, ?)`
        ).bind(ticket, timestamp, lang, pagePath, category, message, contact, notifyStatus, ua).run();
        stored = true;
      } catch (dbErr) {
        console.error('D1 execution failed:', dbErr.message || dbErr);
        return new Response(JSON.stringify({ ok: false, ticket, stored: false, notified, error: 'storage_failed' }), {
          status: 500,
          headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        });
      }
    }

    // Contract: If stored is true, return ok: true. If webhook failed, notified is false (warning contract)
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
    return new Response(JSON.stringify({ ok: false, stored: false, notified: false, error: 'storage_failed' }), {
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
