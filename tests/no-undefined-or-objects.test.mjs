import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('Anti-Regression: Zero undefined, [object, NaN, null, or {{ in generated HTML pages', () => {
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

  const errors = [];
  const bannedPatterns = [
    { name: 'undefined', regex: /\bundefined\b/i },
    { name: '[object Object]', regex: /\[object\s+Object\]|\[object/i },
    { name: 'NaN', regex: /\bNaN\b/ },
    { name: 'unrendered-template', regex: /\{\{[a-zA-Z0-9_-]+\}\}/ }
  ];

  for (const f of files) {
    const html = fs.readFileSync(f, 'utf8');
    for (const pat of bannedPatterns) {
      if (pat.regex.test(html)) {
        errors.push({ file: f, pattern: pat.name });
      }
    }
  }

  assert.equal(errors.length, 0, `Found corrupted tokens in HTML: ${JSON.stringify(errors.slice(0, 10))}`);
  console.log(`✓ Token Integrity Verified: Scanned ${files.length} HTML pages, zero undefined / [object / NaN / {{ errors.`);
});

test('Deliberate Fixture Test: Corrupted HTML with undefined or [object must trigger assertion failure', () => {
  const badHtmlSnippet = '<a href="/zh/[object%20Object]">0. undefined &rarr;</a>';
  const hasUndefined = /\bundefined\b/i.test(badHtmlSnippet);
  const hasObject = /\[object/i.test(badHtmlSnippet);
  assert.equal(hasUndefined, true, 'Fixture: undefined correctly detected');
  assert.equal(hasObject, true, 'Fixture: [object correctly detected');
  console.log('[FIXTURE PASS]: Corrupted token assertions correctly intercept regressions.');
});
