import test from 'node:test';
import assert from 'node:assert/strict';

function hexToRgb(hex) {
  const clean = hex.replace('#', '').trim();
  if (clean.length === 3) {
    return [parseInt(clean[0] + clean[0], 16), parseInt(clean[1] + clean[1], 16), parseInt(clean[2] + clean[2], 16)];
  }
  return [parseInt(clean.slice(0, 2), 16), parseInt(clean.slice(2, 4), 16), parseInt(clean.slice(4, 6), 16)];
}

function srgbToLinear(val) {
  const c = val / 255.0;
  return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
}

function relativeLuminance(rgb) {
  return 0.2126 * srgbToLinear(rgb[0]) + 0.7152 * srgbToLinear(rgb[1]) + 0.0722 * srgbToLinear(rgb[2]);
}

function contrastRatio(hex1, hex2) {
  const l1 = relativeLuminance(hexToRgb(hex1));
  const l2 = relativeLuminance(hexToRgb(hex2));
  const lighter = Math.max(l1, l2);
  const darker = Math.min(l1, l2);
  return (lighter + 0.05) / (darker + 0.05);
}

test('Contrast Fixture Test: Deliberate Bad Grey-on-White Th Header Must Fail', () => {
  // Deliberate bad fixture: #f1f5f9 (light grey background) with #ffffff (white text)
  const badThBg = '#f1f5f9';
  const badThFg = '#ffffff';
  const ratio = contrastRatio(badThBg, badThFg);
  
  // Asserts that the bad fixture fails the 4.5:1 minimum contrast threshold
  assert.ok(ratio < 4.5, `Fixture check: expected bad contrast ratio < 4.5, got ${ratio.toFixed(2)}`);
  console.log(`[FIXTURE CHECK RESULT]: Bad grey-on-white header has contrast ratio ${ratio.toFixed(2)}:1 (failed WCAG threshold 4.5:1 as expected).`);
  
  // Now assert that it would trigger a test failure if used in production
  assert.equal(ratio >= 4.5, false, `Verification guard correctly rejects poor contrast ${ratio.toFixed(2)}:1`);
});
