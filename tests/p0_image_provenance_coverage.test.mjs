import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

const mapPath = 'content/catalog/provenance_map.json';
assert.ok(fs.existsSync(mapPath), 'content/catalog/provenance_map.json must exist');

const list = JSON.parse(fs.readFileSync(mapPath, 'utf8'));
assert.ok(list.length > 0, 'Provenance map must not be empty');

let unmapped = 0;
for (const item of list) {
  if (item.status === '来源未登记') {
    console.error(`Unregistered image found: ${item.file}`);
    unmapped++;
  }
}

console.log(`[Provenance Coverage] Total: ${list.length}, Unregistered: ${unmapped}, Coverage: ${((list.length - unmapped) / list.length * 100).toFixed(1)}%`);
assert.equal(unmapped, 0, 'All images in assets/ must have provenance records');
