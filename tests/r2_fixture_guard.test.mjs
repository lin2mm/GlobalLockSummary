import fs from 'node:fs';
import assert from 'node:assert/strict';

const fixturePath = 'tests/fixtures/bad_page.html';
assert.ok(fs.existsSync(fixturePath), 'Fixture file must exist');

const content = fs.readFileSync(fixturePath, 'utf8');

// Rule checks
const hasProhibitedWords = /100%\s*Verified|彻底解决|杜绝/.test(content);
const hasDuplicateWords = /Nuki\s+Nuki/.test(content);
const hasOutlinks = /href=/.test(content);

assert.ok(hasProhibitedWords, 'Fixture must trigger prohibited words');
assert.ok(hasDuplicateWords, 'Fixture must trigger adjacent duplicate words');
assert.ok(!hasOutlinks, 'Fixture must fail outlinks rule (no href)');

console.log('✓ R2 bad fixture guard passed: fixture correctly detected as FAIL.');
