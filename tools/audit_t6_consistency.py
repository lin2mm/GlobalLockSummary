import json

# 1. Torque Audit
print("=== T6.1 Torque Audit Across Catalog and Matrices ===")
with open("content/catalog/engineering-matrices.json", "r", encoding="utf-8") as f:
    matrices = json.load(f)

for m in matrices.get("M2_torque_motor", []):
    print(f"Lock: {m['lock_model_id']}, Operating: {m['operating_torque']}, Peak: {m['peak_torque']}, Provenance: {m['provenance']}")

# 2. Check 75 vs 74
with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    g = json.load(f)

print(f"\n=== T6.4 Gallery Count Check ===")
print(f"Gallery items total: {len(g)}")
uk_anz = [x for x in g if x.get("block") == "uk-anz"]
print(f"uk-anz items count: {len(uk_anz)}")

