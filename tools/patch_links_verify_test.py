with open("tests/links-target-verify.test.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Update test to check for either aria-label or visually-hidden appended span
old_check = """        // Verify aria-label
        if (isEn && !attrs.includes('Opens in new tab')) {
          anomalies.push({ file: f, link: m[0], reason: 'EN link missing English aria-label' });
        } else if (!isEn && !attrs.includes('在新标签页打开')) {
          anomalies.push({ file: f, link: m[0], reason: 'ZH link missing Chinese aria-label' });
        }"""

new_check = """        // Verify accessibility: must have either aria-label or visually-hidden appended indicator
        const fullLinkText = html.slice(m.index, m.index + 500);
        const hasAccessibleIndicator = isEn 
          ? (attrs.includes('Opens in new tab') || fullLinkText.includes('Opens in new tab'))
          : (attrs.includes('在新标签页打开') || fullLinkText.includes('在新标签页打开'));
        if (!hasAccessibleIndicator) {
          anomalies.push({ file: f, link: m[0], reason: isEn ? 'EN link missing indicator' : 'ZH link missing indicator' });
        }"""

if old_check in code:
    code = code.replace(old_check, new_check)
    with open("tests/links-target-verify.test.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated links-target-verify.test.mjs successfully!")
else:
    print("WARNING: old_check not found in tests/links-target-verify.test.mjs!")
