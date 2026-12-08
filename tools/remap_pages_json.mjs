import fs from 'node:fs';

const pages = JSON.parse(fs.readFileSync('content/catalog/pages.json', 'utf8'));

// Re-map logic:
// Stage 0: Competitor teardowns, comparisons, brands, reviews
// Stage 1: Recognize locks, lock catalog, categories, standards, lock families
// Stage 2: Dimension references, drilling templates, tolerances, installation envelope
// Stage 3: Torque, current, battery, powertrain, motor sizing
// Stage 4: Sensor architecture, DPS/BPS sensing, Matter mapping
// Stage 5: Motor protection, strike binding, anti-jamming
// Stage 6: Open items, field issues, coverage gaps, installation cases

for (const p of pages) {
  const url = p.url.toLowerCase();
  
  if (url.includes('competitor') || url.includes('brands') || url.includes('tedee-2022') || url.includes('danalock')) {
    p.stage = 0;
  } else if (url.includes('/locks/') || url.includes('categories/') || url.includes('indigenous') || url.includes('standards/')) {
    p.stage = 1;
  } else if (url.includes('dimension') || url.includes('drilling') || url.includes('tolerance') || url.includes('adapters') || url.includes('envelope')) {
    p.stage = 2;
  } else if (url.includes('torque') || url.includes('power') || url.includes('battery') || url.includes('motor')) {
    p.stage = 3;
  } else if (url.includes('sensor') || url.includes('state-sensing') || url.includes('frame-module') || url.includes('matter')) {
    p.stage = 4;
  } else if (url.includes('drive-protection') || url.includes('jamming') || url.includes('binding') || url.includes('anti-jam')) {
    p.stage = 5;
  } else if (url.includes('field-issues') || url.includes('install-gallery') || url.includes('open-items') || url.includes('data')) {
    p.stage = 6;
  } else {
    // Default fallback based on path depth
    if (url.includes('design-guide')) p.stage = 1;
    else p.stage = 1; // General lock guide belongs to Stage 1
  }
}

const dist = {};
for (const p of pages) {
  dist[p.stage] = (dist[p.stage] || 0) + 1;
}

console.log('New Distribution:');
console.log(JSON.stringify(dist, null, 2));

const total = pages.length;
for (const [st, cnt] of Object.entries(dist)) {
  const pct = (cnt / total * 100).toFixed(1);
  console.log(`Stage ${st}: ${cnt} pages (${pct}%)`);
}

fs.writeFileSync('content/catalog/pages.json', JSON.stringify(pages, null, 2), 'utf8');
console.log('✓ Successfully remapped and wrote content/catalog/pages.json');
