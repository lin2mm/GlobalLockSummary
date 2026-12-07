import test from 'node:test';
import assert from 'node:assert/strict';

test('P2 Formula Verification: Mechanical Angular Velocity and Electrical Current Calculations', () => {
  const PI = Math.PI;

  // 1. Angular velocity calculation
  const n = 10; // rpm
  const omega = (2 * PI * n) / 60;
  const ratio = (2 * PI) / 60;
  assert.ok(Math.abs(ratio - 0.104719755) < 1e-6, '2*pi/60 must equal ~0.10472');
  assert.ok(Math.abs(omega - 1.04719755) < 1e-4, 'omega for 10 rpm must equal ~1.0472 rad/s');

  // 2. Scenario 1: Euro Single Point (1.2 N·m, 10 rpm, 3.7V, eta=0.35)
  const T1 = 1.2;
  const P_mech1 = T1 * omega; // 1.2566 W
  const P_elec1 = P_mech1 / 0.35; // 3.5904 W
  const I_est1 = P_elec1 / 3.7; // 0.9703 A -> ~0.97 A
  assert.equal(I_est1.toFixed(2), '0.97');

  // 3. Scenario 2: Euro Enhanced (1.5 N·m, 10 rpm, 3.7V, eta=0.35)
  const T2 = 1.5;
  const P_mech2 = T2 * omega; // 1.5707 W
  const P_elec2 = P_mech2 / 0.35; // 4.488 W
  const I_est2 = P_elec2 / 3.7; // 1.213 A -> ~1.21 A
  assert.equal(I_est2.toFixed(2), '1.21');

  // 4. Scenario 3: High Torque (2.0 N·m, 10 rpm, 3.7V, eta=0.35)
  const T3 = 2.0;
  const P_mech3 = T3 * omega;
  const P_elec3 = P_mech3 / 0.35;
  const I_est3 = P_elec3 / 3.7;
  assert.equal(I_est3.toFixed(2), '1.62');

  // 5. Scenario 4: High Speed (1.5 N·m, 20 rpm, 3.7V, eta=0.35)
  const omega_20 = (2 * PI * 20) / 60;
  const I_est4 = (1.5 * omega_20) / (0.35 * 3.7);
  assert.equal(I_est4.toFixed(2), '2.43');

  // 6. Scenario 5: Low Speed Multipoint (3.0 N·m, 5 rpm, 3.7V, eta=0.35)
  const omega_5 = (2 * PI * 5) / 60;
  const I_est5 = (3.0 * omega_5) / (0.35 * 3.7);
  assert.equal(I_est5.toFixed(2), '1.21');

  console.log('✓ All 5 torque/current engineering formula cases mathematically verified!');
});
