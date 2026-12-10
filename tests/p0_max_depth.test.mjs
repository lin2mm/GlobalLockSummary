import fs from 'node:fs';
import assert from 'node:assert/strict';

const result = JSON.parse(fs.readFileSync('docs/verify-report.json', 'utf8'));
assert.ok(result, 'Verify report must exist');

// Run check_depth
import { execSync } from 'node:child_process';
const out = execSync('node tools/check_depth.mjs').toString();
assert.ok(out.includes('Pages with depth > 3: 0'), 'Max click depth must be <= 3 for all localized pages');

console.log('✓ P0 max depth check passed: zero pages have depth > 3.');
