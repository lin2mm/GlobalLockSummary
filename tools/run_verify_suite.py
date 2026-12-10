import json, os, subprocess, re

print("=== STARTING FULL VERIFY SUITE (Q15 & L8) ===")

report = {
    "pages_checked": 0,
    "checks_performed": 0,
    "p0_failures": 0,
    "p1_failures": 0,
    "p2_warnings": 0,
    "layers": {}
}

# 1. Static Layer
cmd = ["node", "build.mjs"]
res = subprocess.run(cmd, capture_output=True, text=True)
total_disk_html = 0
for root, dirs, files in os.walk("_site"):
    for f in files:
        if f.endswith(".html"):
            total_disk_html += 1

report["pages_checked"] = total_disk_html
report["checks_performed"] = 1

if res.returncode == 0:
    report["layers"]["layer_1_static"] = {"status": "PASS", "details": f"Built {total_disk_html} pages"}
else:
    report["p0_failures"] += 1
    report["layers"]["layer_1_static"] = {"status": "FAIL", "error": res.stderr}

# 2. Layered test suite
tests = [
    ("tests/no-duplicate-h1.test.mjs", "layer_1_h1"),
    ("tests/no-unrendered-placeholders.test.mjs", "layer_1_placeholders"),
    ("tests/no-private-output.test.mjs", "layer_6_privacy"),
    ("tests/no-cjk-in-english.test.mjs", "layer_2_language"),
    ("tests/dynamic-nav-counter.test.mjs", "layer_3_data_sync"),
    ("tests/links-target-verify.test.mjs", "layer_4_links_target"),
    ("tests/contrast-and-style-eval.test.mjs", "layer_4_static_contrast"),
    ("tests/accessible-name-guard.test.mjs", "layer_4_accessible_name"),
    ("tests/home-consistency.test.mjs", "layer_3_home_consistency"),
    ("tests/no-undefined-or-objects.test.mjs", "layer_1_token_integrity"),
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets"),
    ("tests/p0-locks-view.test.mjs", "layer_7_locks_gallery_view"),
    ("tools/check_images.mjs", "layer_8_image_integrity_and_alt"),
    ("tests/p0-image-fixture-fail.test.mjs", "layer_8_image_fixture_guard"),
    ("tests/p0-no-html-internal-links.test.mjs", "layer_9_clean_internal_urls"),
    ("tests/p0-archive-tags.test.mjs", "layer_10_archive_tags_integrity"),
    ("tests/f2-no-duplicate-words-h1.test.mjs", "layer_11_no_duplicate_words_h1"),
    ("tests/r2_fixture_guard.test.mjs", "layer_12_r2_fixture"),
    ("tests/p1_stage_distribution.test.mjs", "layer_13_stage_distribution"),
    ("tests/p0_accessibility_unreachable.test.mjs", "layer_14_accessibility_reachability"),
    ("tests/p0_max_depth.test.mjs", "layer_15_max_click_depth"),
    ("tests/p0_image_sources_verify.test.mjs", "layer_16_image_sources_license"),
    ("tests/p0_engineering_matrices_guard.test.mjs", "layer_17_engineering_matrices_and_kmap"),
    ("tests/p0_image_provenance_coverage.test.mjs", "layer_18_image_provenance_coverage")
]

for script, layer in tests:
    if os.path.exists(script):
        r = subprocess.run(["node", script], capture_output=True, text=True)
        report["checks_performed"] += 1
        if r.returncode == 0:
            report["layers"][layer] = {"status": "PASS"}
        else:
            report["p1_failures"] += 1
            report["layers"][layer] = {"status": "FAIL", "output": r.stdout[:200] + r.stderr[:200]}

# Output json report
os.makedirs("docs", exist_ok=True)
with open("docs/verify-report.json", "w") as f:
    json.dump(report, f, indent=2)

print(json.dumps(report, indent=2))
print("=== VERIFY SUITE COMPLETED ===")
