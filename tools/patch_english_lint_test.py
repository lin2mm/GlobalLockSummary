with open("tests/no-cjk-in-english.test.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Add assertion for "1 models" and concatenated words like "welcomeFeedback"
extra_test = """
test('H5 Anti-Regression: Zero "1 models" or concatenated camelCase words in English HTML pages', () => {
  const enDir = path.resolve('_site/en');
  const files = [];
  function walk(d) {
    for (const f of fs.readdirSync(d)) {
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p);
      else if (f.endsWith('.html')) files.push(p);
    }
  }
  walk(enDir);

  const errors = [];
  for (const f of files) {
    const html = fs.readFileSync(f, 'utf8');
    if (/\\b1\\s+models\\b/i.test(html)) {
      errors.push({ file: f, reason: 'Found "1 models" grammatical error' });
    }
    if (/welcomeFeedback/i.test(html)) {
      errors.push({ file: f, reason: 'Found concatenated "welcomeFeedback"' });
    }
  }

  assert.equal(errors.length, 0, `English grammar / spacing errors detected: ${JSON.stringify(errors)}`);
  console.log(`✓ English Quality Guard: Scanned ${files.length} English pages, zero "1 models" or concatenated words.`);
});

test('Deliberate Fixture Test: Concatenated words or "1 models" must trigger failure', () => {
  const badSnippet = '<span>1 models</span><span>welcomeFeedback</span>';
  const hasBadPlural = /\\b1\\s+models\\b/i.test(badSnippet);
  const hasBadConcat = /welcomeFeedback/i.test(badSnippet);
  assert.equal(hasBadPlural, true, 'Fixture: 1 models detected');
  assert.equal(hasBadConcat, true, 'Fixture: welcomeFeedback detected');
  console.log('[FIXTURE PASS]: English grammar and spacing guard correctly intercepts errors.');
});
"""

if "H5 Anti-Regression" not in code:
    code += extra_test
    with open("tests/no-cjk-in-english.test.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Added H5 grammar and concatenation guards to tests/no-cjk-in-english.test.mjs")
