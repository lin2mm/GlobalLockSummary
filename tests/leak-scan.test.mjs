import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const SITE = join(process.cwd(), '_site');

function getAllHtmlFiles(dir) {
  let files = [];
  for (const item of readdirSync(dir)) {
    const full = join(dir, item);
    const s = statSync(full);
    if (s.isDirectory()) {
      if (item !== 'assets') files = files.concat(getAllHtmlFiles(full));
    } else if (item.endsWith('.html')) {
      files.push(full);
    }
  }
  return files;
}

test('Q5 Extended Leak and Self-Check Guard across Generated HTML Pages', () => {
  const htmlFiles = getAllHtmlFiles(SITE);
  assert.ok(htmlFiles.length >= 350, 'Must have at least 350 generated HTML pages');

  const forbiddenPatterns = [
    { name: 'Raw LaTeX $$', regex: /\$\$/ },
    { name: 'Raw LaTeX \\frac', regex: /\\frac/ },
    { name: 'Raw LaTeX \\omega', regex: /\\omega/ },
    { name: 'Unresolved mustache {{gallery}}', regex: /\{\{gallery\}\}/ },
    { name: 'Unresolved mustache {{wizard}}', regex: /\{\{wizard\}\}/ },
    { name: 'JavaScript undefined in tag', regex: />\s*undefined\s*</ },
    { name: 'JavaScript [object Object]', regex: /\[object Object\]/ },
    { name: 'Unrendered box drawing +---', regex: /\+---/ },
    { name: 'Unrendered box arrow ──>', regex: /──>/ },
  ];

  let violations = [];

  for (const file of htmlFiles) {
    const content = readFileSync(file, 'utf8');
    const rel = file.replace(SITE, '');

    for (const pat of forbiddenPatterns) {
      if (pat.regex.test(content)) {
        violations.push({ file: rel, issue: pat.name });
      }
    }

    // Check SVG bilingual consistency: English pages must not load -zh.svg
    if (rel.startsWith('/en/')) {
      if (content.includes('-zh.svg')) {
        violations.push({ file: rel, issue: 'English page includes -zh.svg' });
      }
    }
  }

  if (violations.length > 0) {
    console.error('Extended leak scan violations found:', violations.slice(0, 10));
  }
  assert.equal(violations.length, 0, `Found ${violations.length} leak scan violations`);
  console.log(`✓ Scanned ${htmlFiles.length} HTML files: 100% clean of all extended Q5 leak patterns!`);
});
