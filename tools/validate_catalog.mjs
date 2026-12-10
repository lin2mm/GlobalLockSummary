import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = process.cwd();

// 1. Validate gallery.json
const galleryPath = join(ROOT, 'content/catalog/gallery.json');
if (!existsSync(galleryPath)) {
  console.error('FAIL: gallery.json missing');
  process.exit(1);
}
const gallery = JSON.parse(readFileSync(galleryPath, 'utf8'));
if (!Array.isArray(gallery) || gallery.length < 50) {
  console.error('FAIL: gallery.json must have at least 50 items');
  process.exit(1);
}

// Check unique IDs
const idSet = new Set();
for (const item of gallery) {
  if (!item.id) {
    console.error('FAIL: item missing id');
    process.exit(1);
  }
  if (idSet.has(item.id)) {
    console.error(`FAIL: duplicate id ${item.id}`);
    process.exit(1);
  }
  idSet.add(item.id);
}

// 2. Validate facts.json
const factsPath = join(ROOT, 'content/catalog/facts.json');
if (!existsSync(factsPath)) {
  console.error('FAIL: facts.json missing');
  process.exit(1);
}
const facts = JSON.parse(readFileSync(factsPath, 'utf8'));
const factIdSet = new Set();
for (const f of facts) {
  if (!f.fact_id) {
    console.error('FAIL: fact missing fact_id');
    process.exit(1);
  }
  if (factIdSet.has(f.fact_id)) {
    console.error(`FAIL: duplicate fact_id ${f.fact_id}`);
    process.exit(1);
  }
  factIdSet.add(f.fact_id);
}

// 3. Validate sources.json
const sourcesPath = join(ROOT, 'content/catalog/sources.json');
if (!existsSync(sourcesPath)) {
  console.error('FAIL: sources.json missing');
  process.exit(1);
}
const sources = JSON.parse(readFileSync(sourcesPath, 'utf8'));
const srcIdSet = new Set();
for (const s of sources) {
  if (!s.id) {
    console.error('FAIL: source missing id');
    process.exit(1);
  }
  if (srcIdSet.has(s.id)) {
    console.error(`FAIL: duplicate source id ${s.id}`);
    process.exit(1);
  }
  srcIdSet.add(s.id);
}

console.log(`OK: catalog data valid. Gallery=${gallery.length}, Facts=${facts.length}, Sources=${sources.length}`);
