import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('C1 & C3 Accessible Name Guard: aria-label must not overwrite visible link text', () => {
  const siteDir = path.resolve('_site');
  const files = [];
  function walk(d) {
    for (const f of fs.readdirSync(d)) {
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p);
      else if (f.endsWith('.html')) files.push(p);
    }
  }
  walk(siteDir);

  let badLinksCount = 0;
  for (const f of files) {
    const html = fs.readFileSync(f, 'utf8');
    const matches = html.matchAll(/<a\b([^>]*?)>([\s\S]*?)<\/a>/gis);
    for (const m of matches) {
      const attrs = m[1];
      if (/\baria-label\s*=\s*["'](在新标签页打开|Opens in new tab)["']/i.test(attrs)) {
        badLinksCount++;
      }
    }
  }

  assert.equal(badLinksCount, 0, `Expected 0 links with destructive aria-label, found ${badLinksCount}`);
  console.log(`✓ Accessible Name Verified: Scanned ${files.length} pages, 0 links overwrite visible text.`);
});

test('Deliberate Fixture Test: Link with aria-label overwriting visible text must trigger failure', () => {
  const badLink = '<a href="https://example.com" aria-label="在新标签页打开">查看锁具详细资料</a>';
  const isDestructive = /\baria-label\s*=\s*["'](在新标签页打开|Opens in new tab)["']/i.test(badLink);
  assert.equal(isDestructive, true, 'Fixture check: destructive aria-label must be detected');
  console.log('[FIXTURE PASS]: Destructive aria-label correctly detected and would fail assertion.');
});
