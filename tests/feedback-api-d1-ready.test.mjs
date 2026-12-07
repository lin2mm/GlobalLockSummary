import test from 'node:test';
import assert from 'node:assert/strict';
import { onRequestPost } from '../functions/api/feedback.js';

test('R0f Feedback API: D1 Ready + No Turnstile + No Webhook Contract Test', async () => {
  // Mock D1 DB object
  let insertedRecord = null;
  const mockDB = {
    prepare: (query) => ({
      bind: (...args) => ({
        run: async () => {
          insertedRecord = args;
          return { success: true };
        }
      })
    })
  };

  // 1. D1 bound, NO TURNSTILE_SECRET, NO FEEDBACK_WEBHOOK_URL
  const mockContext = {
    request: new Request('http://localhost/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: 'This is a genuine engineer field test message.',
        category: 'dimension_error',
        page: '/zh/design-guide'
      })
    }),
    env: {
      DB: mockDB
      // TURNSTILE_SECRET is undefined
      // FEEDBACK_WEBHOOK_URL is undefined
    }
  };

  const response = await onRequestPost(mockContext);
  assert.equal(response.status, 200, 'Must return 200 OK when D1 is available without Turnstile');
  const body = await response.json();

  assert.equal(body.ok, true, 'ok must be true');
  assert.equal(body.stored, true, 'stored must be true when D1 succeeds');
  assert.equal(body.notified, false, 'notified must be false when Webhook unconfigured');
  assert.ok(body.ticket && body.ticket.startsWith('GLS-'), 'Must return valid ticket');
  assert.ok(insertedRecord !== null, 'D1 insert query must be executed');

  // 2. Honeypot hit test
  const honeypotContext = {
    request: new Request('http://localhost/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: 'Spam message',
        hp: 'bot_filled_value'
      })
    }),
    env: { DB: mockDB }
  };
  const hpRes = await onRequestPost(honeypotContext);
  assert.equal(hpRes.status, 200);
  const hpBody = await hpRes.json();
  assert.equal(hpBody.ok, true);
  assert.equal(hpBody.stored, false);
  assert.equal(hpBody.ticket, undefined, 'Honeypot must not return ticket');

  console.log('✓ Feedback API correctly handles D1 bound without Turnstile and silent honeypot drop!');
});
