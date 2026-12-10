import fs from 'node:fs';

const targets = [
  { name: 'Wikimedia Commons', url: 'https://commons.wikimedia.org' },
  { name: 'Tedee Official', url: 'https://tedee.com' }
];

console.log('=== K1 Network Capabilities Diagnostic ===');

// Test (c) Node.js fetch
for (const t of targets) {
  try {
    const res = await fetch(t.url, { signal: AbortSignal.timeout(4000) });
    console.log(`[Node fetch] ${t.name}: HTTP ${res.status}`);
  } catch (err) {
    console.log(`[Node fetch] ${t.name}: FAILED (${err.message})`);
  }
}
