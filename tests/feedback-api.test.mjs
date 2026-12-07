import test from 'node:test';
import assert from 'node:assert/strict';
import { onRequestPost } from '../functions/api/feedback.js';
import { onRequestGet } from '../functions/api/feedback-config.js';

test('T10 & T12: Feedback API and Config tests', async (t) => {
  // 1. Missing config returns ok: false, 503
  await t.test('Missing config returns ok: false, 503 not_configured', async () => {
    const req = new Request('https://globallocksummary.pages.dev/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Valid test message here' }),
    });
    const res = await onRequestPost({ request: req, env: {} });
    assert.equal(res.status, 503);
    const data = await res.json();
    assert.equal(data.ok, false);
    assert.equal(data.error, 'not_configured');
  });

  // 2. Short message returns ok: false, 400
  await t.test('Short message returns ok: false, 400 missing_fields', async () => {
    const req = new Request('https://globallocksummary.pages.dev/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'hi' }),
    });
    const res = await onRequestPost({ request: req, env: { DB: {} } });
    assert.equal(res.status, 400);
    const data = await res.json();
    assert.equal(data.ok, false);
    assert.equal(data.error, 'missing_fields');
  });

  // 3. Honeypot filled returns ok: true, stored: false without ticket
  await t.test('Honeypot filled returns ok: true, stored: false without ticket', async () => {
    const req = new Request('https://globallocksummary.pages.dev/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'I am a spam bot', website: 'http://spam.org' }),
    });
    const res = await onRequestPost({ request: req, env: { DB: {} } });
    assert.equal(res.status, 200);
    const data = await res.json();
    assert.equal(data.ok, true);
    assert.equal(data.stored, false);
    assert.equal(data.notified, false);
    assert.equal(data.ticket, undefined);
  });

  // 4. Webhook warning contract when notification fails
  await t.test('Webhook failure returns warning notify_failed', async () => {
    const mockDB = {
      prepare: () => ({
        bind: () => ({
          run: async () => ({ success: true }),
        }),
      }),
    };
    const req = new Request('https://globallocksummary.pages.dev/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Legitimate engineer observation on backset' }),
    });
    // Webhook pointing to non-existent endpoint to simulate failure
    const originalFetch = globalThis.fetch;
    globalThis.fetch = async () => new Response('Error', { status: 500 });
    try {
      const res = await onRequestPost({
        request: req,
        env: { DB: mockDB, FEEDBACK_WEBHOOK_URL: 'https://webhook.invalid' },
      });
      assert.equal(res.status, 200);
      const data = await res.json();
      assert.equal(data.ok, true);
      assert.equal(data.stored, true);
      assert.equal(data.notified, false);
      assert.equal(data.warning, 'notify_failed');
    } finally {
      globalThis.fetch = originalFetch;
    }
  });

  // 5. D1 execution failure returns ok: false, 500 storage_failed
  await t.test('D1 execution failure returns ok: false, 500 storage_failed', async () => {
    const mockDB = {
      prepare: () => ({
        bind: () => ({
          run: async () => {
            throw new Error('D1 internal disk error');
          },
        }),
      }),
    };
    const req = new Request('https://globallocksummary.pages.dev/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Legitimate test message for DB failure test' }),
    });
    const res = await onRequestPost({ request: req, env: { DB: mockDB } });
    assert.equal(res.status, 500);
    const data = await res.json();
    assert.equal(data.ok, false);
    assert.equal(data.stored, false);
    assert.equal(data.error, 'storage_failed');
  });

  // 6. Runtime config endpoint GET /api/feedback-config
  await t.test('GET /api/feedback-config returns client-safe config', async () => {
    const res = await onRequestGet({
      env: { TURNSTILE_SITE_KEY: '0x4SITEKEY', FEEDBACK_FORM_URL: 'https://tally.so/r/sample' },
    });
    assert.equal(res.status, 200);
    const data = await res.json();
    assert.equal(data.ok, true);
    assert.equal(data.turnstileSiteKey, '0x4SITEKEY');
    assert.equal(data.formUrl, 'https://tally.so/r/sample');
  });
});
