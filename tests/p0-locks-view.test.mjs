import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('P0-2: Locks Picture Card View & Table View integrity', () => {
  const zhLocks = fs.readFileSync('_site/zh/locks/index.html', 'utf8');
  const enLocks = fs.readFileSync('_site/en/locks/index.html', 'utf8');
  const zhTable = fs.readFileSync('_site/zh/locks/table.html', 'utf8');
  const enTable = fs.readFileSync('_site/en/locks/table.html', 'utf8');

  // 1. Both index pages have gallery-grid and view-switch
  assert.ok(zhLocks.includes('gallery-grid'), 'zh locks must have gallery-grid');
  assert.ok(enLocks.includes('gallery-grid'), 'en locks must have gallery-grid');
  assert.ok(zhLocks.includes('view-switch'), 'zh locks must have view switch');
  assert.ok(zhLocks.includes('原表格已移至表格速查'), 'zh locks must note that table is moved');

  // 2. Both table pages have <table> and sticky first column
  assert.ok(zhTable.includes('<table'), 'zh table must have table');
  assert.ok(enTable.includes('<table'), 'en table must have table');
  assert.ok(zhTable.includes('position: sticky; left: 0'), 'zh table must have sticky first column');

  // 3. Count cards vs gallery.json
  const gallery = JSON.parse(fs.readFileSync('content/catalog/gallery.json', 'utf8'));
  const cardMatches = zhLocks.match(/class="gallery-card\b/g) || [];
  assert.equal(cardMatches.length, gallery.length, `Expected ${gallery.length} cards, got ${cardMatches.length}`);

  // 4. Interlinking between two views
  assert.ok(zhLocks.includes('locks/table'), 'zh locks links to table');
  assert.ok(zhTable.includes('locks/'), 'zh table links to picture cards');
  console.log(`✓ P0-2 Locks Picture Cards & Table View verified: ${cardMatches.length} cards match gallery.json, dual-views interlinked.`);
});
