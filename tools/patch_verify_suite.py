with open("tools/run_verify_suite.py", "r", encoding="utf-8") as f:
    code = f.read()

# Update run_verify_suite.py to rename contrast to static_contrast, and add home_consistency and accessible_name
old_tests = """    ("tests/links-target-verify.test.mjs", "layer_4_links_target"),
    ("tests/contrast-and-style-eval.test.mjs", "layer_4_contrast"),
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")"""

new_tests = """    ("tests/links-target-verify.test.mjs", "layer_4_links_target"),
    ("tests/contrast-and-style-eval.test.mjs", "layer_4_static_contrast"),
    ("tests/accessible-name-guard.test.mjs", "layer_4_accessible_name"),
    ("tests/home-consistency.test.mjs", "layer_3_home_consistency"),
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")"""

code = code.replace(old_tests, new_tests)
with open("tools/run_verify_suite.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated tools/run_verify_suite.py successfully!")
