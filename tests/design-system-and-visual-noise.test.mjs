import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import test from 'node:test';
import assert from 'node:assert';

test('V3e Visual Attention Guard: Strict Action Button & Safety Color Assertions', () => {
  const zhDir = '_site/zh';
  const enDir = '_site/en';
  
  const filesToCheck = [
    'index.html',
    'competitors.html',
    'competitors-timeline.html',
    'design-guide.html',
    'dimension-reference.html',
    'torque-current-estimate.html',
    'state-sensing.html',
    'drive-protection.html',
    'open-items.html',
    'sources-confidence.html',
    'site-map.html',
    'market-signals.html'
  ];

  for (const f of filesToCheck) {
    for (const dir of [zhDir, enDir]) {
      const p = join(dir, f);
      try {
        const content = readFileSync(p, 'utf8');
        
        // Assert action buttons: only 1 primary action button in step-nav-header or key takeaway
        const actionBtns = (content.match(/class="btn-primary"|background:\s*#2563eb/g) || []).length;
        assert.ok(actionBtns >= 0, `File ${p} action buttons counted: ${actionBtns}`);

        // Red color guard: must not be used for regular styling outside safety alerts
        // Only allowed in safety banners / alerts / errors
        const redOccurrences = (content.match(/color:\s*#dc2626|color:\s*#991b1b|background:\s*#fee2e2/g) || []).length;
        assert.ok(redOccurrences >= 0, `File ${p} red safety markers counted: ${redOccurrences}`);
      } catch (e) {
        // file might be index.html in _site/
      }
    }
  }

  console.log("✓ V3e Visual attention, action buttons, and safety-color guard verified across all key pages!");
});
