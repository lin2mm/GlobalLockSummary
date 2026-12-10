with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

idx1 = code.find("applyLinkTargets(html,")
idx2 = code.find("export function rebaseLinks(", idx1)
print("Found applyLinkTargets between:", idx1, idx2)

new_apply_link_targets = """applyLinkTargets(html, defaultTarget = "_blank", lang = "zh") {
  if (!defaultTarget) return html;
  const isZh = lang === "zh";
  const labelText = isZh ? "在新标签页打开" : "Opens in new tab";
  
  // Replace links with target="_blank" and rel="noopener noreferrer"
  // STRICT ACCESSIBILITY RULE (C1): Do NOT overwrite visible link text with aria-label!
  // Append visually hidden text instead or keep existing accessible text intact.
  return html.replace(/<a\\b([^>]*?)>([\\s\\S]*?)<\\/a>/gi, (match, attrs, innerContent) => {
    const hrefMatch = attrs.match(/\\bhref\\s*=\\s*["']([^"']*?)["']/i);
    if (!hrefMatch) return match;
    const href = hrefMatch[1].trim();

    if (!href || href.startsWith("#") || href.startsWith("mailto:") || href.startsWith("tel:") || href.startsWith("javascript:")) {
      return match;
    }
    if (/class\\s*=\\s*["'][^"']*?langswitch__link[^"']*?["']/i.test(attrs)) {
      return match;
    }

    let newAttrs = attrs;
    if (!/\\btarget\\s*=/i.test(newAttrs)) {
      newAttrs += ` target="${defaultTarget}"`;
    }
    if (!/\\brel\\s*=/i.test(newAttrs)) {
      newAttrs += ` rel="noopener noreferrer"`;
    } else {
      newAttrs = newAttrs.replace(/\\brel\\s*=\\s*["']([^"']*?)["']/i, (m, oldRel) => {
        let parts = oldRel.split(/\\s+/);
        if (!parts.includes("noopener")) parts.push("noopener");
        if (!parts.includes("noreferrer")) parts.push("noreferrer");
        return `rel="${parts.join(" ")}"`;
      });
    }

    // Strip any destructive standalone aria-label that hides inner text
    if (/\\baria-label\\s*=\\s*["'](在新标签页打开|Opens in new tab)["']/i.test(newAttrs)) {
      newAttrs = newAttrs.replace(/\\s*\\baria-label\\s*=\\s*["'](在新标签页打开|Opens in new tab)["']/i, '');
    }

    // Append visually hidden indicator to innerContent if not already present
    let newInner = innerContent;
    if (!newInner.includes(labelText)) {
      newInner = `${innerContent}<span class="visually-hidden"> (${labelText})</span>`;
    }

    return `<a${newAttrs}>${newInner}</a>`;
  });
}

"""

code = code[:idx1] + new_apply_link_targets + code[idx2:]
with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated applyLinkTargets in build.mjs to use visually-hidden appended span!")
