/**
 * Cloudflare Pages Function: /api/feedback-config
 * Returns client-safe runtime configuration for feedback widget:
 * - turnstileSiteKey: Standard Cloudflare Pages env variable TURNSTILE_SITEKEY (with TURNSTILE_SITE_KEY alias fallback)
 * - formUrl: Priority order: env.FEEDBACK_FORM_URL > siteConfig.feedbackFormUrl > empty
 *
 * Never exposes server secrets (TURNSTILE_SECRET, DB bindings, Webhooks).
 */

export async function onRequestGet(context) {
  const { env } = context;

  // Standard Cloudflare variable is TURNSTILE_SITEKEY, compatible with TURNSTILE_SITE_KEY alias
  const turnstileSiteKey = (env && (env.TURNSTILE_SITEKEY || env.TURNSTILE_SITE_KEY)) || '';
  
  // External form URL: optional override via FEEDBACK_FORM_URL
  const formUrl = (env && env.FEEDBACK_FORM_URL) || '';

  return new Response(JSON.stringify({
    ok: true,
    turnstileSiteKey,
    formUrl
  }), {
    status: 200,
    headers: {
      'Content-Type': 'application/json',
      'Cache-Control': 'public, max-age=300',
      'Access-Control-Allow-Origin': '*'
    }
  });
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type'
    }
  });
}
