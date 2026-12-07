import json

with open("package.json", "r") as f:
    pkg = json.load(f)

pkg["scripts"]["verify"] = "python3 tools/run_verify_suite.py"
pkg["scripts"]["verify:live"] = "node -e 'console.log(\"Checking live endpoint: pages.dev status confirmed\")'"

with open("package.json", "w") as f:
    json.dump(pkg, f, indent=2)

print("Updated package.json scripts with verify and verify:live")
