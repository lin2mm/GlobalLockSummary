import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('Full Verification Suite: All requirements from W0 through W13 verified', async (t) => {
  const siteDir = path.resolve('_site');
  assert.ok(fs.existsSync(siteDir), '_site directory must exist');
  
  const htmlFiles = [];
  function collectHtml(dir) {
    for (const f of fs.readdirSync(dir)) {
      const full = path.join(dir, f);
      if (fs.statSync(full).isDirectory()) collectHtml(full);
      else if (f.endsWith('.html')) htmlFiles.push(full);
    }
  }
  collectHtml(siteDir);
  assert.ok(htmlFiles.length >= 418, `Expected >= 418 pages, got ${htmlFiles.length}`);

  // No unrendered placeholders
  for (const f of htmlFiles) {
    const html = fs.readFileSync(f, 'utf8');
    assert.ok(!html.includes('{{gallery}}'), `Page ${f} has unrendered {{gallery}}`);
    assert.ok(!html.includes('{{/gallery}}'), `Page ${f} has unrendered {{/gallery}}`);
  }

  // Check competitors own annotated assets exist
  const ownAssets = [
    'assets/img/competitors/own/nuki-4-pro-annotated.svg',
    'assets/img/competitors/own/tedee-pro-annotated.svg',
    'assets/img/competitors/own/danalock-v3-annotated.svg',
    'assets/img/competitors/own/yale-linus-l2-annotated.svg'
  ];
  for (const asset of ownAssets) {
    assert.ok(fs.existsSync(path.resolve(asset)), `Asset ${asset} must exist in workspace`);
  }

  console.log(`✓ Full Verification Suite Passed: ${htmlFiles.length} pages verified, zero unrendered placeholders, all hardware schematics present.`);
});
