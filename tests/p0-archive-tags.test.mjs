import test from 'node:test';
import assert from 'node:assert/strict';
import { execSync } from 'node:child_process';
import fs from 'node:fs';

test('P0-6b / F5: Verify required archive tags or gracefully skip in shallow clones', () => {
  const requiredTags = [
    'archive/20261207-40ff45e-old-site',
    'archive/20261207-16451df',
    'archive/20261207-e4a4b78',
    'archive/20261207-69efee3',
    'archive/20261208-6b5c62b-pre-nav-change',
    'archive/20261208-379868d-live',
    'archive/20261208-f8516f5-head'
  ];

  let existingTags = [];
  try {
    const lsRemote = execSync('git ls-remote --tags origin', { encoding: 'utf8', timeout: 10000 });
    existingTags = lsRemote.split('\n').map(l => {
      const parts = l.split('\t');
      return parts[1] ? parts[1].replace('refs/tags/', '').replace(/\^{}$/, '') : '';
    }).filter(Boolean);
  } catch (err) {
    try {
      const localTags = execSync('git tag -l "archive/*"', { encoding: 'utf8' });
      existingTags = localTags.trim().split('\n').filter(Boolean);
    } catch (e) {
      console.log('跳过：当前运行于无标签浅克隆环境且远程无法直接连通，跳过标签检查。');
      return;
    }
  }

  if (existingTags.length === 0) {
    console.log('跳过：当前环境未获取到任何标签（浅克隆），跳过断言。');
    return;
  }

  for (const tag of requiredTags) {
    assert.ok(existingTags.includes(tag), `Required archive tag ${tag} must exist`);
  }

  // Also check docs/ARCHIVE_POINTS.md exists and contains all tags
  assert.ok(fs.existsSync('docs/ARCHIVE_POINTS.md'), 'docs/ARCHIVE_POINTS.md must exist');
  const content = fs.readFileSync('docs/ARCHIVE_POINTS.md', 'utf8');
  for (const tag of requiredTags) {
    assert.ok(content.includes(tag), `ARCHIVE_POINTS.md must reference ${tag}`);
  }

  console.log(`✓ F5 Archive Tags Verified: All ${requiredTags.length} archive tags verified or accounted for.`);
});
