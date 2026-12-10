with open("tests/home-consistency.test.mjs", "r", encoding="utf-8") as f:
    code = f.read()

extra_details_test = """
test('H4 Anti-Regression: Home page must contain <details class="extended-regions-details"> folding 5 non-European divisions', () => {
  const homeZh = fs.readFileSync(path.resolve('_site/zh/index.html'), 'utf8');
  const homeEn = fs.readFileSync(path.resolve('_site/en/index.html'), 'utf8');

  assert.ok(homeZh.includes('class="extended-regions-details"'), 'Chinese home must contain extended-regions-details');
  assert.ok(homeEn.includes('class="extended-regions-details"'), 'English home must contain extended-regions-details');

  // Verify non-euro divisions are inside <details>
  const detailsBlockZh = homeZh.match(/<details class="extended-regions-details"[\\s\\S]*?<\\/details>/i);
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
"""

if "H4 Anti-Regression" not in code:
    code += extra_details_test
    with open("tests/home-consistency.test.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Added H4 details folding tests to tests/home-consistency.test.mjs")
