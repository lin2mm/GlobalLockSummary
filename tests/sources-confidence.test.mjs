import { test } from 'node:test';
import assert from 'node:assert';
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

test('T2: Sources & Confidence Links and Page Verification', async (t) => {
  const zhSources = join('_site', 'zh', 'sources-confidence.html');
  const enSources = join('_site', 'en', 'sources-confidence.html');

  assert.strictEqual(existsSync(zhSources), true, 'zh sources-confidence.html must exist');
  assert.strictEqual(existsSync(enSources), true, 'en sources-confidence.html must exist');

  const zhHtml = readFileSync(zhSources, 'utf-8');
  const enHtml = readFileSync(enSources, 'utf-8');

  // Assert essential anchors exist
  assert.ok(zhHtml.includes('id="tier-definitions"'), 'zh must have #tier-definitions');
  assert.ok(zhHtml.includes('id="pages-status-summary"'), 'zh must have #pages-status-summary');
  assert.ok(zhHtml.includes('id="public-sources-list"'), 'zh must have #public-sources-list');

  assert.ok(enHtml.includes('id="tier-definitions"'), 'en must have #tier-definitions');
  assert.ok(enHtml.includes('id="pages-status-summary"'), 'en must have #pages-status-summary');
  assert.ok(enHtml.includes('id="public-sources-list"'), 'en must have #public-sources-list');

  // Check linking from euro-locks-overview
  const zhOverview = readFileSync(join('_site', 'zh', 'euro-locks-overview.html'), 'utf-8');
  assert.ok(zhOverview.includes('/zh/sources-confidence'), 'euro-locks-overview must link to /zh/sources-confidence');
});
