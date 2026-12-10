with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

rule_61 = """
### Rule 61: European Hardware Architecture Standard, Subpage Decomposition & URL Pretty Canonicalization

1. **European Hardware Architecture 7-Core Portal Framework**:
   - The European hardware overview (`/zh/euro-locks-overview`, `/en/euro-locks-overview`) strictly enforces an ultra-streamlined layout: (1) concise header, (2) 1:1 proportional cross-section schematic SVG, (3) 7 core lock portals (Euro Mortise, Euro Lift-to-lock, UK uPVC, UK 5-lever, Nordic Oval, Swiss Round Ø22mm, UK Oval/Rim), and (4) 7x5 design retrofit matrix.
   - Heavy physical catalogs (22 items) are decoupled to `/zh/euro-locks-catalog` (`/en/euro-locks-catalog`); historical vendor comparisons are decoupled to `/zh/tedee-2022-smart-locks-compared` (`/en/tedee-2022-smart-locks-compared`).
2. **Lock Families Expansion & Distinctions (17 Families vs 74 Gallery Items)**:
   - Lock family categories expanded from 15 to 17 by officially integrating `nordic-oval-cylinder` and `swiss-round-cylinder`.
   - Global catalog gallery items strictly maintain 74 entries (different statistical scope: 17 standardized lock families vs 74 discrete real-world hardware models).
3. **Clean Pretty URL Standard Across Static Output**:
   - All internal navigation anchors, sitemap.xml `<loc>`, canonical links, hreflang alternates, and llms.txt references strictly omit `.html` extension (aligning with Cloudflare Pages 308 redirect normalization rules).
   - Machine-readable JSON mirrors are backed up at `/data/pages/euro-locks-overview.zh.json` and `.en.json`.
"""

if "Rule 61" not in text:
    text = text.strip() + "\n" + rule_61
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Appended Rule 61 to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md")
else:
    print("Rule 61 already present")
