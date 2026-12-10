import os
import re

links = [
    "/zh/identify",
    "/zh/locks",
    "/zh/measure",
    "/zh/engineering-matrices",
    "/zh/competitors",
    "/zh/design-guide",
    "/zh/torque-current-estimate",
    "/zh/adapters",
    "/zh/field-issues",
    "/zh/competitors-timeline",
    "/zh/market-signals",
    "/zh/data",
    "/zh/search"
]

print("=== Checking Task Portal Paths HTTP 200 File Existence ===")
for l in links:
    # Resolve to _site file
    rel = l.lstrip("/")
    target_html = os.path.join("_site", rel + ".html")
    target_idx = os.path.join("_site", rel, "index.html")
    exists = os.path.exists(target_html) or os.path.exists(target_idx)
    status = "200 OK (Exists)" if exists else "404 NOT FOUND"
    print(f"| `{l}` | {status} |")
