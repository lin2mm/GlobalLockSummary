import fs from 'node:fs';

const gallery = JSON.parse(fs.readFileSync('content/catalog/gallery.json', 'utf8'));

const map = new Map();
for (const item of gallery) {
  const code = item.code;
  const proj = item.specs?.projection || item.projection || '';
  const bore = item.specs?.boreDiameter || item.boreDiameter || '';
  const ratio = item.retrofitDesign?.recommendedRatio || '';
  const eff = item.retrofitDesign?.targetEfficiency || '';
  
  const key = `${proj} | ${bore} | ${ratio} | ${eff}`;
  if (!map.has(key)) map.set(key, []);
  map.get(key).push(code);
}

console.log('--- REPEATED PARAMETER COMBINATIONS IN GALLERY.JSON (>= 2) ---');
let dupGroups = 0;
for (const [k, codes] of map.entries()) {
  if (codes.length >= 2 && k !== ' |  |  | ') {
    dupGroups++;
    console.log(`[Combination]: ${k}`);
    console.log(`  Items (${codes.length}): ${codes.join(', ')}`);
  }
}
console.log(`Total duplicate parameter groups found: ${dupGroups}`);
