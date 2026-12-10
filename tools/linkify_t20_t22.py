import re

def update_guide(file_path, is_zh=True):
    with open(file_path, 'r', encoding='utf-8') as fp:
        content = fp.read()

    # In Table 2: Dimension parameters
    # Change measure links to dimension-reference links
    if is_zh:
        content = content.replace('/zh/measure#3-锁芯长度', '/zh/dimension-reference#euro-cylinder')
        content = content.replace('/zh/measure#5-方轴', '/zh/dimension-reference#euro-mortise')
        content = content.replace('/zh/measure#1-背距', '/zh/dimension-reference#euro-mortise')
        content = content.replace('/zh/measure#4-面板', '/zh/dimension-reference#strike-box')
        content = content.replace('/zh/measure#6-门厚', '/zh/dimension-reference#strike-box')
        content = content.replace('/zh/multipoint-locks#pz-pending-note', '/zh/dimension-reference#multipoint')
    else:
        content = content.replace('/en/measure#3-cylinder-length', '/en/dimension-reference#euro-cylinder')
        content = content.replace('/en/measure#5-spindle', '/en/dimension-reference#euro-mortise')
        content = content.replace('/en/measure#1-backset', '/en/dimension-reference#euro-mortise')
        content = content.replace('/en/measure#4-faceplate', '/en/dimension-reference#strike-box')
        content = content.replace('/en/measure#6-door-thickness', '/en/dimension-reference#strike-box')
        content = content.replace('/en/multipoint-locks#pz-pending-note', '/en/dimension-reference#multipoint')

    # Add target="_blank" rel="noopener noreferrer" and accessibility label to quick lookup links in tables
    # Match links inside table cells that don't have target="_blank"
    def repl_link(m):
        full = m.group(0)
        href = m.group(1)
        text = m.group(2)
        if 'target=' in full:
            return full
        if href.startswith('#'):
            return full # keep anchor in same tab
        aria = '在新标签页打开' if is_zh else 'opens in a new tab'
        # Add ↗ if not already present
        display_text = text
        if '↗' not in display_text and '&nearr;' not in display_text:
            display_text = display_text.replace('→', '↗').replace('&rarr;', '&#8599;')
            if '↗' not in display_text and '&#8599;' not in display_text:
                display_text += ' ↗'
        return f'<a href="{href}" target="_blank" rel="noopener noreferrer" aria-label="{text} ({aria})"{full[full.find(">"):-len(text)-4]}>{display_text}</a>'

    # Apply to links with style inside tables
    content = re.sub(r'<a href="([^"]+)"([^>]*style="[^"]*"[^>]*)>(.*?)</a>', repl_link, content)

    with open(file_path, 'w', encoding='utf-8') as fp:
        fp.write(content)
    print(f"Updated {file_path}")

update_guide('content/pages/zh/design-guide.md', is_zh=True)
update_guide('content/pages/en/design-guide.md', is_zh=False)
