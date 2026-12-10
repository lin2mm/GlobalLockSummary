with open("tools/run_verify_suite.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let us dynamically count layers and pages
old_block = """# 1. Static Layer
cmd = ["node", "build.mjs"]
res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode == 0:
    m = re.search(r"built (\d+) pages", res.stdout)
    report["pages_checked"] = int(m.group(1)) if m else 433
    report["layers"]["layer_1_static"] = {"status": "PASS", "details": f"Built {report['pages_checked']} pages"}
else:
    report["p0_failures"] += 1
    report["layers"]["layer_1_static"] = {"status": "FAIL", "error": res.stderr}

# 2. Language & Anti-leak Layer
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
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")
]"""

new_block = """# 1. Static Layer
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
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")
]"""

code = code.replace(old_block, new_block)
with open("tools/run_verify_suite.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated tools/run_verify_suite.py to dynamically count all disk HTML pages and layers!")
