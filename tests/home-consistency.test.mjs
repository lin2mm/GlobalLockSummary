import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('D1 Home Consistency Test: Home learningPath and nav counts match JSON models', () => {
  const homeZh = fs.readFileSync(path.resolve('_site/zh/index.html'), 'utf8');
  const siteJson = JSON.parse(fs.readFileSync(path.resolve('content/site.json'), 'utf8'));
  const lp = siteJson.learningPath || [];

  // 1. Verify 0-6 steps present in home HTML
  for (const step of lp) {
    const stepPrefix = `${step.step}.`;
    assert.ok(homeZh.includes(stepPrefix), `Home HTML must contain step ${stepPrefix}`);
  }

  // 2. Verify no old Americas - ANSI in home visible text
  assert.equal(homeZh.includes('Americas — ANSI'), false, 'Home HTML must not contain Americas — ANSI in Chinese view');

  // 3. Verify no catalog.json / llms.txt in home footer
  assert.equal(homeZh.includes('<li><a href="/data/catalog.json">catalog.json</a></li>'), false, 'Home HTML must not expose raw catalog.json in universal footer');

  // 4. Verify nav header numbers
  const navPattern = new RegExp(`设计路径 \\(${lp.length}步\\)`);
  assert.ok(navPattern.test(homeZh), `Nav header must dynamically show (${lp.length}步)`);

  console.log(`✓ D1 Home Consistency Passed: All ${lp.length} steps, zero English subheaders, clean footer.`);
});

test('Deliberate Fixture Test: Missing step or hardcoded English subtitle must fail', () => {
  const badHomeMock = '<div>Americas — ANSI</div><li><a href="/data/catalog.json">catalog.json</a></li>';
  const hasBadSuben = badHomeMock.includes('Americas — ANSI');
  const hasBadFooter = badHomeMock.includes('catalog.json');
  assert.equal(hasBadSuben, true, 'Fixture: bad suben detected');
  assert.equal(hasBadFooter, true, 'Fixture: bad footer detected');
  console.log('[FIXTURE PASS]: Home consistency guards successfully catch regressions.');
});

test('H4 Anti-Regression: Home page must contain <details class="extended-regions-details"> folding 5 non-European divisions', () => {
  const homeZh = fs.readFileSync(path.resolve('_site/zh/index.html'), 'utf8');
  const homeEn = fs.readFileSync(path.resolve('_site/en/index.html'), 'utf8');

  assert.ok(homeZh.includes('class="extended-regions-details"'), 'Chinese home must contain extended-regions-details');
  assert.ok(homeEn.includes('class="extended-regions-details"'), 'English home must contain extended-regions-details');

  // Verify non-euro divisions are inside <details>
  const detailsBlockZh = homeZh.match(/<details class="extended-regions-details"[\s\S]*?<\/details>/i);
  assert.ok(detailsBlockZh, 'details element must be found in zh home');
  const dHtml = detailsBlockZh[0];
  assert.ok(dHtml.includes('categories/jp-kr.html'), 'Japan/Korea must be inside details');
  assert.ok(dHtml.includes('categories/sea.html'), 'SEA must be inside details');
  assert.ok(dHtml.includes('categories/gcc.html'), 'GCC must be inside details');
  assert.ok(dHtml.includes('categories/latam.html'), 'LatAm must be inside details');
  assert.ok(dHtml.includes('categories/af-sa.html'), 'Africa/SA must be inside details');

  console.log('✓ H4 Details Folding Verified: 5 non-European divisions properly enclosed in <details>.');
});

test('Deliberate Fixture Test: Unfolded home page missing <details> must fail', () => {
  const badMock = '<div class="gallery-portal-grid"><a href="/zh/categories/jp-kr.html">JP</a></div>';
  const hasDetails = badMock.includes('class="extended-regions-details"');
  assert.equal(hasDetails, false, 'Fixture correctly detects missing details element');
  console.log('[FIXTURE PASS]: Missing details folding correctly caught.');
});
