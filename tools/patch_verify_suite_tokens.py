with open("tools/run_verify_suite.py", "r", encoding="utf-8") as f:
    code = f.read()

old_tests = '    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")'
new_tests = """    ("tests/no-undefined-or-objects.test.mjs", "layer_1_token_integrity"),
    ("tests/audit-full-verification.test.mjs", "layer_5_hardware_assets")"""

code = code.replace(old_tests, new_tests)
with open("tools/run_verify_suite.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Added layer_1_token_integrity into tools/run_verify_suite.py")
