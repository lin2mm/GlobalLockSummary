# Define CSS variables to be injected into assets/css/site.css
tokens = """
  /* T3 Unified Design Tokens */
  --brand-primary: #0B1D47;
  --text-main: #0f172a;
  --text-muted: #475569;
  --bg-main: #ffffff;
  --bg-subtle: #f8fafc;
  --border-default: #cbd5e1;
  --border-light: #e2e8f0;
  
  --color-engineering-blue: #1d4ed8;
  --color-engineering-blue-light: #eff6ff;
  
  --status-verified-text: #166534;
  --status-verified-bg: #dcfce7;
  --status-pending-text: #854d0e;
  --status-pending-bg: #fef9c3;
  --status-risk-text: #991b1b;
  --status-risk-bg: #fee2e2;
  --status-unacquired-text: #334155;
  --status-unacquired-bg: #e2e8f0;
  
  --flow-step-deep: #0B1D47;
  --flow-step-mid: #1e4f9c;
  --flow-step-light: #475569;
"""

with open("assets/css/site.css", "r", encoding="utf-8") as f:
    c = f.read()

if "--brand-primary: #0B1D47;" not in c:
    c = c.replace(":root {", f":root {{\n{tokens}")
    with open("assets/css/site.css", "w", encoding="utf-8") as f:
        f.write(c)

print("Injected T3 theme tokens into assets/css/site.css.")
