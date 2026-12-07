import { test } from 'node:test';
import assert from 'node:assert';
import { onRequestPost } from '../functions/api/feedback.js';

function createMockRequest(body, headers = {}) {
  return {
    headers: {
      get(name) {
        const lower = name.toLowerCase();
        if (lower === 'content-type') return headers['content-type'] || 'application/json';
        if (lower === 'user-agent') return headers['user-agent'] || 'test-agent';
        if (lower === 'cf-connecting-ip') return headers['cf-connecting-ip'] || '127.0.0.1';
        return headers[name] || null;
      }
    },
    async json() {
      return body;
    }
  };
}

test('T1: Feedback API tests', async (t) => {
  // 1. Neither DB nor Webhook configured -> ok: false, error: not_configured, 503
  await t.test('Missing config returns ok: false, 503', async () => {
    const req = createMockRequest({ message: 'Hello lock engineer', category: 'spec' });
    const res = await onRequestPost({ request: req, env: {} });
    assert.strictEqual(res.status, 503);
    const data = await res.json();
    assert.strictEqual(data.ok, false);
    assert.strictEqual(data.error, 'not_configured');
  });

  // 2. Message too short -> ok: false, 400
  await t.test('Short message returns ok: false, 400', async () => {
    const req = createMockRequest({ message: 'hi' });
    const res = await onRequestPost({ request: req, env: { DB: {} } });
    assert.strictEqual(res.status, 400);
    const data = await res.json();
    assert.strictEqual(data.ok, false);
    assert.strictEqual(data.error, 'message_too_short');
  });

  // 3. Honeypot filled -> silent drop ok: true, stored: false
  await t.test('Honeypot filled returns ok: true, stored: false', async () => {
    const req = createMockRequest({ message: 'Valid message content', website: 'http://spam.com' });
    const res = await onRequestPost({ request: req, env: { DB: {} } });
    assert.strictEqual(res.status, 200);
    const data = await res.json();
    assert.strictEqual(data.ok, true);
    assert.strictEqual(data.stored, false);
  });

  // 4. D1 success and Webhook success
  await t.test('D1 success and Webhook success', async () => {
    let d1Inserted = false;
    const mockDB = {
      prepare(sql) {
        return {
          bind(...args) {
            return {
              async run() {
                d1Inserted = true;
                return { success: true };
              }
            };
          }
        };
      }
    };

    const req = createMockRequest({ message: 'Detailed feedback on Euro 30/30', category: 'dimension' });
    const res = await onRequestPost({ request: req, env: { DB: mockDB } });
    assert.strictEqual(res.status, 200);
    const data = await res.json();
    assert.strictEqual(data.ok, true);
    assert.strictEqual(data.stored, true);
    assert.ok(data.ticket.startsWith('GLS-'));
    assert.strictEqual(d1Inserted, true);
  });

  // 5. D1 execution failure -> ok: false, error: storage_error, 500
  await t.test('D1 execution failure returns ok: false, 500', async () => {
    const mockDB = {
      prepare(sql) {
        return {
          bind(...args) {
            return {
              async run() {
                throw new Error('D1 internal disk error');
              }
            };
          }
        };
      }
    };

    const req = createMockRequest({ message: 'Detailed feedback on Euro 30/30' });
    const res = await onRequestPost({ request: req, env: { DB: mockDB } });
    assert.strictEqual(res.status, 500);
    const data = await res.json();
    assert.strictEqual(data.ok, false);
    assert.strictEqual(data.error, 'storage_error');
  });
});
