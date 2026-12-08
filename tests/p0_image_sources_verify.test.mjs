import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

const imgSourcesPath = 'content/catalog/image_sources.json';
assert.ok(fs.existsSync(imgSourcesPath), 'content/catalog/image_sources.json must exist');

const sources = JSON.parse(fs.readFileSync(imgSourcesPath, 'utf8'));

// Any image claiming to be real photo ("实物照片") must have source_url and license
for (const item of sources) {
  if (item.kind === '实物照片') {
    assert.ok(item.source_url && item.source_url !== '未获取', `Real photo ${item.file} must have valid source_url`);
    assert.ok(item.license && item.license !== '未获取', `Real photo ${item.file} must have valid license`);
  }
}

// Deliberate check: ensure no self-drawn image is falsely marked as real photo
for (const item of sources) {
  if (item.file.endsWith('.svg')) {
    assert.notEqual(item.kind, '实物照片', `SVG diagram ${item.file} must not be labeled as 实物照片`);
  }
}

console.log(`✓ Image sources integrity check passed (${sources.length} items verified)!`);
