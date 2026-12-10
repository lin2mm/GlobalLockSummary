with open('docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md', 'r', encoding='utf-8') as f:
    text = f.read()

entry = """
### Milestone 2026-12-07: European Overview Streamlining, Subpages Decoupling & Lock Families Expansion (17 Families)
- **Status**: Completed & Verified
- **Scope**:
  1. Streamlined `/zh/euro-locks-overview` and `/en/euro-locks-overview`: First screen shows 1-sentence intro, literature-based 1:1 cross-section schematic SVG, and 4 primary core portals; safety warnings moved to bottom collapsible details.
  2. Subpage Decoupling: Created `/zh/euro-locks-catalog` (and `/en/`) with 22 normalized physical models (eliminated duplicate IDs EU-37/EU-38, removed AU-39, unified UK codes, zero duplicate images, placeholder fallback); created `/zh/tedee-2022-smart-locks-compared` (and `/en/`) with Tedee 2022 captured text and reproduced plain-text matrices.
  3. Integrated 2 New Lock Families: `nordic-oval-cylinder` and `swiss-round-cylinder` (total lock families expanded to 17; gallery items maintained at 74).
  4. URL Pretty Canonicalization: Clean URLs without `.html` in sitemap.xml, canonical, hreflang, and llms.txt.
  5. JSON Mirrors: Emitted `/data/pages/euro-locks-overview.zh.json` and `.en.json`.
"""

if "Milestone 2026-12-07: European Overview Streamlining" not in text:
    text = text.strip() + "\n" + entry
    with open('docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Appended milestone to docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md")
else:
    print("Milestone already present")
