import fs from 'node:fs';
import assert from 'node:assert/strict';

const pages = JSON.parse(fs.readFileSync('content/catalog/pages.json', 'utf8'));

// Count step_page distribution
const stepDist = {};
let stepTotal = 0;

for (const p of pages) {
  if (p.kind === 'step_page') {
    stepDist[p.stage] = (stepDist[p.stage] || 0) + 1;
    stepTotal++;
  }
}

assert.ok(stepTotal > 0, 'Must have step pages');

for (const [st, count] of Object.entries(stepDist)) {
  const pct = (count / stepTotal) * 100;
  assert.ok(pct <= 50.0, `Stage ${st} step_page ratio ${pct.toFixed(1)}% exceeds 50% limit`);
}

// Every stage 0-6 must have at least 1 entry page
for (let s = 0; s <= 6; s++) {
  assert.ok((stepDist[s] || 0) >= 1, `Stage ${s} must have at least 1 step page`);
}

console.log('✓ Stage distribution check passed: all stages <= 50% for step_pages, all stages have entry pages.');
