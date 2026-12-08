import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

function walk(dir) {
  let files = [];
  if (!fs.existsSync(dir)) return files;
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

export function auditH1Duplications(siteDir = '_site') {
  const htmlFiles = walk(siteDir).filter(f => f.endsWith('.html'));
  let duplicates = [];

  for (const f of htmlFiles) {
    const content = fs.readFileSync(f, 'utf8');
    const m = content.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
    if (!m) continue;
    const h1Text = m[1].replace(/<[^>]+>/g, '').trim();
    const dupMatch = h1Text.match(/\b([A-Za-z0-9\u4e00-\u9fa5]{2,})\s+\1\b/i);
    if (dupMatch) {
      duplicates.push({ file: f, h1: h1Text, dup: dupMatch[0] });
    }
  }
  return { duplicates, pagesCount: htmlFiles.length };
}

test('F2: No Page Shall Have Adjacent Duplicate Words in H1', () => {
  const result = auditH1Duplications('_site');
  assert.equal(result.duplicates.length, 0, `Found ${result.duplicates.length} duplicate word H1 headings: ${JSON.stringify(result.duplicates.slice(0, 5))}`);
  console.log(`✓ F2 Anti-Duplication: Verified ${result.pagesCount} pages, zero adjacent duplicate words in H1.`);
});

test('F2 Fixture Test: Intentionally duplicated word in H1 must trigger assertion error', () => {
  const tmpDir = path.join('/tmp', 'fixture_dup_h1_' + Date.now());
  fs.mkdirSync(tmpDir, { recursive: true });
  fs.writeFileSync(path.join(tmpDir, 'page.html'), '<html><body><h1>Nuki Nuki Ultra Smart Lock</h1></body></html>', 'utf8');
  
  const res = auditH1Duplications(tmpDir);
  console.log(`[FIXTURE INTERCEPTION]: Caught ${res.duplicates.length} duplicate word H1`);
  assert.equal(res.duplicates.length, 1);
  assert.equal(res.duplicates[0].dup, 'Nuki Nuki');

  fs.rmSync(tmpDir, { recursive: true, force: true });
});
