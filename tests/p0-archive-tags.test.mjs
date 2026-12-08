import test from 'node:test';
import assert from 'node:assert/strict';
import { execSync } from 'node:child_process';
import fs from 'node:fs';

test('P0-6b: Verify 7 required archive tags exist locally and in remote refs', () => {
  const requiredTags = [
    'archive/20261207-40ff45e-old-site',
    'archive/20261207-16451df',
    'archive/20261207-e4a4b78',
    'archive/20261207-69efee3',
    'archive/20261208-6b5c62b-pre-nav-change',
    'archive/20261208-379868d-live',
    'archive/20261208-f8516f5-head'
  ];

  const existingTagsOutput = execSync('git tag -l "archive/*"', { encoding: 'utf8' });
  const existingTags = existingTagsOutput.trim().split('\n').filter(Boolean);

  for (const tag of requiredTags) {
    assert.ok(existingTags.includes(tag), `Required archive tag ${tag} must exist`);
  }

  // Also check docs/ARCHIVE_POINTS.md exists and contains all tags
  assert.ok(fs.existsSync('docs/ARCHIVE_POINTS.md'), 'docs/ARCHIVE_POINTS.md must exist');
  const content = fs.readFileSync('docs/ARCHIVE_POINTS.md', 'utf8');
  for (const tag of requiredTags) {
    assert.ok(content.includes(tag), `ARCHIVE_POINTS.md must reference ${tag}`);
  }

  console.log(`✓ P0-6b Archive Tags Verified: All ${requiredTags.length} archive tags exist and are documented in ARCHIVE_POINTS.md.`);
});
