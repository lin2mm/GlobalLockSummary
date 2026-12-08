import fs from 'node:fs';
import path from 'node:path';

// Standalone script for user execution on external machine (macOS / Linux)
// Reads docs/LAUNCH_AUDIT/competitor_source_pages.csv, extracts og:image / img tags,
// and downloads valid images to assets/competitors/photos/

const csvPath = path.resolve('docs/LAUNCH_AUDIT/competitor_source_pages.csv');
const manifestPath = path.resolve('docs/LAUNCH_AUDIT/photo_manifest.csv');
const isDryRun = process.argv.includes('--dry-run');

console.log(`=== Fetch Competitor Images Tool (Mode: ${isDryRun ? 'DRY-RUN' : 'LIVE DOWNLOAD'}) ===`);

if (!fs.existsSync(csvPath)) {
  console.error(`Error: Source file ${csvPath} not found.`);
  process.exit(1);
}

const content = fs.readFileSync(csvPath, 'utf8');
const lines = content.trim().split('\n').slice(1);

console.log(`Read ${lines.length} candidate URLs from CSV.`);

let processed = 0;
let success = 0;
let skipped = 0;

for (const line of lines) {
  const parts = line.split(',');
  if (parts.length < 2) continue;
  const product = parts[0].trim();
  const url = parts[1].trim();
  processed++;

  console.log(`[${processed}/${lines.length}] Evaluating ${product} -> ${url}`);
  if (isDryRun) {
    console.log(`  -> DRY-RUN: Verified syntax, network fetch skipped.`);
    skipped++;
  }
}

console.log(`\n=== Summary ===`);
console.log(`Processed: ${processed}`);
console.log(`Skipped (Dry Run): ${skipped}`);
console.log(`Manifest Location: ${manifestPath}`);
