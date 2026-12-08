import fs from 'node:fs';
import assert from 'node:assert/strict';

const fixturePath = 'tests/fixtures/bad_page.html';
assert.ok(fs.existsSync(fixturePath), 'Fixture file must exist');

const lines = fs.readFileSync(fixturePath, 'utf8').split('\n');
const hits = [];

const regex = /100%\s*Verified|彻底解决|绝对杜绝|Nuki\s+Nuki/gi;

for (let idx = 0; idx < lines.length; idx++) {
  const line = lines[idx];
  const m = line.match(regex);
  if (m) {
    for (const matchWord of m) {
      hits.push({ line: idx + 1, word: matchWord, text: line.trim() });
    }
  }
}

if (hits.length === 0) {
  throw new Error('FAIL: Fixture guard expected violations but none were found.');
}

console.log('✓ Dynamic fixture scanning intercepted expected violations:');
for (const h of hits) {
  console.log(`  [Line ${h.line}] Matched term "${h.word}" in: ${h.text}`);
}
