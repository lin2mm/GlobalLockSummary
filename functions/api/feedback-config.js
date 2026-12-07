/**
 * Cloudflare Pages Function: /api/feedback-config
 * Returns client-safe runtime configuration for feedback widget:
 * - turnstileSiteKey: Public sitekey for Cloudflare Turnstile bot verification (empty if unconfigured)
 * - formUrl: Public URL to fallback external feedback form (e.g. Tally / Google Forms)
 *
 * Never exposes secrets (TURNSTILE_SECRET, DB tokens, Webhooks).
 */

export async function onRequestGet(context) {
  const { env } = context;

  const turnstileSiteKey = (env && env.TURNSTILE_SITE_KEY) || '';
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
