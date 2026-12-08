import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { auditImages } from '../tools/check_images.mjs';

test('P0-3b Fixture Test: Image audit tool must intercept missing image files and empty alt attributes', () => {
  const tmpFixtureDir = path.join('/tmp', 'fixture_test_site_' + Date.now());
  fs.mkdirSync(path.join(tmpFixtureDir, 'assets'), { recursive: true });

  // Place one valid image on disk
  fs.writeFileSync(path.join(tmpFixtureDir, 'assets', 'valid.svg'), '<svg></svg>', 'utf8');

  // 1. Create a bad HTML page with 1 missing image and 2 empty/missing alt
  const badHtml = `<!DOCTYPE html><html><body>
    <img src="/assets/non_existent_fake_image_12345.jpg" alt="Valid Alt Text" />
    <img src="/assets/valid.svg" alt="" />
    <img src="/assets/valid.svg" />
  </body></html>`;
  
  fs.writeFileSync(path.join(tmpFixtureDir, 'index.html'), badHtml, 'utf8');

  const audit = auditImages(tmpFixtureDir);
  console.log(`[DELIBERATE FIXTURE INTERCEPTION]: Missing files detected = ${audit.missingFiles.length}, Empty alt detected = ${audit.emptyAlt.length}`);
  
  assert.equal(audit.missingFiles.length, 1, 'Must detect 1 missing image file');
  assert.equal(audit.emptyAlt.length, 2, 'Must detect 2 missing/empty alt attributes');

  // Clean up
  fs.rmSync(tmpFixtureDir, { recursive: true, force: true });
});
