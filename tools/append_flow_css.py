css = """
/* Flow step container */
.home-engineer-flow {
  background: var(--bg-subtle, #f8fafc);
  border: 1px solid var(--border-default, #cbd5e1);
  border-radius: var(--radius-card, 8px);
  padding: 1.25rem;
  margin-bottom: 2rem;
}
"""
with open("assets/css/site.css", "r", encoding="utf-8") as f:
    c = f.read()

if ".home-engineer-flow {" not in c:
    c += "\n" + css
    with open("assets/css/site.css", "w", encoding="utf-8") as f:
        f.write(c)
    print("Added .home-engineer-flow to assets/css/site.css")
