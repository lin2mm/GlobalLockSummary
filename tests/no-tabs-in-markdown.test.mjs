import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

function walkDir(dir) {
  let results = [];
  const list = fs.readdirSync(dir);
  for (const file of list) {
    const fullPath = path.join(dir, file);
    const stat = fs.statSync(fullPath);
    if (stat.isDirectory()) {
      results = results.concat(walkDir(fullPath));
    } else if (file.endsWith('.md')) {
      results.push(fullPath);
    }
  }
  return results;
}

test('Anti-Regression: Zero tab characters allowed in Markdown pages', () => {
  const mdFiles = walkDir('content/pages');
  const violations = [];

  for (const filePath of mdFiles) {
    const content = fs.readFileSync(filePath, 'utf-8');
    const lines = content.split('\n');
    lines.forEach((line, idx) => {
      if (line.includes('\t')) {
        violations.push(`${filePath}:${idx + 1}`);
      }
    });
  }

  assert.strictEqual(
    violations.length,
    0,
    `Markdown pages must not contain tab characters (\\t). Found violations:\n${violations.join('\n')}`
  );
});
