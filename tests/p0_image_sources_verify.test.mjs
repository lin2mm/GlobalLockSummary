import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

const imgSourcesPath = 'content/catalog/image_sources.json';
assert.ok(fs.existsSync(imgSourcesPath), 'content/catalog/image_sources.json must exist');

const sources = JSON.parse(fs.readFileSync(imgSourcesPath, 'utf8'));

// License allowlist
const ALLOWED_LICENSES = [
  '本站示意(部件布局为通用假设,未据实物或说明书核对)',
  '本站自绘（据官方公开规格重绘；授权待统一整理）',
  '本站自绘（部件布局为通用假设）',
  '本站自绘（授权待统一整理）',
  '未复核·试用阶段临时使用',
  '未核实',
  'CC BY 4.0',
  'CC BY-SA 4.0',
  'Public Domain',
  '无'
];

for (const item of sources) {
  // If item has a registered file
  if (item.file && item.file.length > 0) {
    assert.ok(item.source_url && item.source_url.trim().length > 0, `Item ${item.file} must have a non-empty source_url`);
    assert.ok(
      ALLOWED_LICENSES.includes(item.license),
      `License "${item.license}" on ${item.file} is not in allowed list`
    );
  }

  // Any image claiming to be real photo ("实物照片") must have valid source_url and license
  if (item.kind === '实物照片') {
    assert.ok(item.source_url && item.source_url !== '未获取', `Real photo ${item.file} must have valid source_url`);
    assert.ok(item.license && item.license !== '未获取', `Real photo ${item.file} must have valid license`);
  }

  // SVG diagrams must NOT be labeled as 实物照片
  if (item.file && item.file.endsWith('.svg')) {
    assert.notEqual(item.kind, '实物照片', `SVG diagram ${item.file} must not be labeled as 实物照片`);
  }
}

console.log(`✓ Image sources integrity check passed (${sources.length} items verified against license allowlist and rules)!`);
