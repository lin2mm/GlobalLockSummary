import re

for lang in ['zh', 'en']:
    p = f'content/pages/{lang}/design-guide.md'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    
    # Fix broken anchor tags like: aria-label=" style="color: ...
    c = re.sub(r'aria-label=" style="[^"]*" \(([^)]+)\)"> style="[^"]*" ↗</a>', r'aria-label="\1" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a>', c)
    # Fix any remaining broken LaTeX in EN
    c = c.replace('$P = \\tau \\times &omega;$', 'P = &tau; &times; &omega;')
    c = c.replace('&times;', '×')
    
    with open(p, 'w', encoding='utf-8') as f:
        f.write(c)

print("Cleaned up design-guide anchors and LaTeX!")
