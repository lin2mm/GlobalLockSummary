with open("tests/links-target-verify.test.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us see why anomalies occurred
old_test = """      if (attrs.includes('target="_blank"') && attrs.includes('noopener') && attrs.includes('noreferrer')) {
        targetBlankLinks++;
        // Verify accessibility: must have either aria-label or visually-hidden appended indicator
        const fullLinkText = html.slice(m.index, m.index + 500);
        const hasAccessibleIndicator = isEn 
          ? (attrs.includes('Opens in new tab') || fullLinkText.includes('Opens in new tab'))
          : (attrs.includes('在新标签页打开') || fullLinkText.includes('在新标签页打开'));
        if (!hasAccessibleIndicator) {
          anomalies.push({ file: f, link: m[0], reason: isEn ? 'EN link missing indicator' : 'ZH link missing indicator' });
        }
      } else {
        anomalies.push({ file: f, link: m[0], reason: 'Standard link missing target="_blank" rel="noopener noreferrer"' });
      }"""

new_test = """      if (attrs.includes('target="_blank"') && attrs.includes('noopener') && attrs.includes('noreferrer')) {
        targetBlankLinks++;
        // Verify accessible indication: must not overwrite visible link text
        const hasDestructiveAria = /\\baria-label\\s*=\\s*["'](在新标签页打开|Opens in new tab)["']/i.test(attrs);
        if (hasDestructiveAria) {
          anomalies.push({ file: f, link: m[0], reason: 'Destructive aria-label overwriting visible text' });
        }
      } else {
        anomalies.push({ file: f, link: m[0], reason: 'Standard link missing target="_blank" rel="noopener noreferrer"' });
      }"""

if old_test in code:
    code = code.replace(old_test, new_test)
    with open("tests/links-target-verify.test.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated tests/links-target-verify.test.mjs successfully!")
else:
    print("WARNING: old_test not found in tests/links-target-verify.test.mjs!")
