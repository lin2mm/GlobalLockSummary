import fs from 'node:fs';
import assert from 'node:assert/strict';

const data = JSON.parse(fs.readFileSync('content/catalog/engineering-matrices.json', 'utf8'));

for (const m1 of data.M1_compatibility) {
  if (m1.compatibility_status && m1.compatibility_status.includes('Verified')) {
    assert.ok(m1.evidence && (m1.evidence.startsWith('http') || fs.existsSync(m1.evidence)), 
      `Verified entry must have file or url evidence: ${JSON.stringify(m1)}`);
  }
}

for (const m2 of data.M2_torque_motor) {
  assert.ok(!m2.verification_status.includes('官方规格/台架'), 'M2 must not claim physical bench verification without records');
}

for (const m3 of data.M3_adapter_manufacturing) {
  if (m3.CAD_reference && !m3.CAD_reference.includes('未获取')) {
    assert.ok(fs.existsSync(m3.CAD_reference), `CAD reference must exist on disk: ${m3.CAD_reference}`);
  }
}

console.log('✓ Matrix rigor assertions passed: Verified status strictly guarded.');
