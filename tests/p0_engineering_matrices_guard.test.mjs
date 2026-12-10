import fs from 'node:fs';
import assert from 'node:assert/strict';

// Verify content/catalog/engineering-matrices.json
const matrixPath = 'content/catalog/engineering-matrices.json';
assert.ok(fs.existsSync(matrixPath), 'content/catalog/engineering-matrices.json must exist');

const data = JSON.parse(fs.readFileSync(matrixPath, 'utf8'));
assert.ok(data.M1_compatibility && data.M1_compatibility.length >= 3, 'M1 must contain at least 3 models');
assert.ok(data.M2_torque_motor && data.M2_torque_motor.length >= 3, 'M2 must contain at least 3 models');
assert.ok(data.M3_adapter_manufacturing && data.M3_adapter_manufacturing.length >= 3, 'M3 must contain at least 3 models');

// Verify lock_model_id consistency across M1, M2, M3
const m1Models = new Set(data.M1_compatibility.map(i => i.lock_model_id));
const m2Models = new Set(data.M2_torque_motor.map(i => i.lock_model_id));
const m3Models = new Set(data.M3_adapter_manufacturing.map(i => i.lock_model_id));

assert.ok(m1Models.has('US-27') && m2Models.has('US-27') && m3Models.has('US-27'), 'US-27 must be linked across M1, M2, M3');
assert.ok(m1Models.has('EU-19') && m2Models.has('EU-19') && m3Models.has('EU-19'), 'EU-19 must be linked across M1, M2, M3');
assert.ok(m1Models.has('JP-43') && m2Models.has('JP-43') && m3Models.has('JP-43'), 'JP-43 must be linked across M1, M2, M3');

// Verify Knowledge Map pages contain interactive script
for (const lang of ['zh', 'en']) {
  const kmapPath = `content/pages/${lang}/knowledge-map.md`;
  assert.ok(fs.existsSync(kmapPath), `${kmapPath} must exist`);
  const content = fs.readFileSync(kmapPath, 'utf8');
  assert.ok(content.includes('<script>'), `${kmapPath} must contain interactive <script>`);
  assert.ok(content.includes('filterKnowledgeMap'), `${kmapPath} must contain filterKnowledgeMap function`);
}

console.log('✓ Engineering matrices and knowledge map integrity gate passed!');
