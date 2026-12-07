with open('content/pages/en/competitors-loqed-touch.md', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('内机: 284 × 60 × 29 mm; 外机: 51 × 51 × 11 mm', 'Indoor: 284 × 60 × 29 mm; Outdoor: 51 × 51 × 11 mm')
c = c.replace('内置 Wi-Fi 2.4GHz, BLE 5.0', 'Built-in Wi-Fi 2.4GHz, BLE 5.0')
with open('content/pages/en/competitors-loqed-touch.md', 'w', encoding='utf-8') as f:
    f.write(c)

with open('content/pages/en/competitors-switchbot-lock-pro.md', 'r', encoding='utf-8') as f:
    c2 = f.read()
c2 = c2.replace('Matter over Thread (通过 Hub 2 桥接), BLE 5.0', 'Matter over Thread (via Hub 2 bridge), BLE 5.0')
with open('content/pages/en/competitors-switchbot-lock-pro.md', 'w', encoding='utf-8') as f:
    f.write(c2)

print("Fixed CJK in en competitors subpages!")
