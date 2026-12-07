import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

function getLuminance(r, g, b) {
  const a = [r, g, b].map(v => {
    v /= 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
  return a[0] * 0.2126 + a[1] * 0.7152 + a[2] * 0.0722;
}

function getContrast(rgb1, rgb2) {
  const lum1 = getLuminance(...rgb1);
  const lum2 = getLuminance(...rgb2);
  const brightest = Math.max(lum1, lum2);
  const darkest = Math.min(lum1, lum2);
  return (brightest + 0.05) / (darkest + 0.05);
}

// Predefined palette colors used in table headers across site
const PALETTES = {
  // Dark header: #0f172a background with #ffffff text
  dark_slate: { bg: [15, 23, 42], fg: [255, 255, 255] },
  // Slate header: #1e293b background with #f8fafc text
  slate_header: { bg: [30, 41, 59], fg: [248, 250, 252] },
  // Light grey header: #f1f5f9 background with #0f172a text
  light_slate: { bg: [241, 245, 249], fg: [15, 23, 42] },
  // Light blue header: #f8fafc background with #0f172a text
  soft_slate: { bg: [248, 250, 252], fg: [15, 23, 42] }
};

let allPass = true;
for (const [name, color] of Object.entries(PALETTES)) {
  const ratio = getContrast(color.bg, color.fg);
  console.log(`Table Header Style [${name}]: contrast ratio = ${ratio.toFixed(2)}:1`);
  if (ratio < 4.5) {
    console.error(`FAIL: ${name} contrast ratio ${ratio.toFixed(2)} is less than WCAG 4.5:1`);
    allPass = false;
  }
}

if (!allPass) {
  process.exit(1);
} else {
  console.log('✓ All table header color styles strictly satisfy WCAG AA 4.5:1 contrast requirement!');
}
