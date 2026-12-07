import re

with open('content/pages/en/competitors-timeline.md', 'r', encoding='utf-8') as fp:
    c = fp.read()

# Replace any Chinese characters or annotations in English timeline
replacements = [
    ("(含原装旋钮总成)", "(including original knob assembly)"),
    ("电池", "batteries"),
    ("Apple HomeKit 原生芯片", "Apple HomeKit native co-processor"),
    ("内置测试", "internal testing"),
    ("(内部测试)", "(internal field validation)"),
    ("内置 Power Pack 可充电锂电池包", "Built-in rechargeable Li-ion Power Pack"),
    ("无需网桥", "no bridge required"),
    ("注: 固件 Matter 1.2 认证于 2024 初全面推送", "Note: Firmware Matter 1.2 certification officially rolled out in early 2024"),
    ("Power Pack 可充电锂电池包", "Power Pack rechargeable Li-ion battery pack"),
    ("内置 Wi-Fi", "built-in Wi-Fi"),
    ("主体圆柱体净尺寸，不含外饰圈", "Net body cylinder, excluding decorative ring"),
    ("内置一体化锂离子可充电电池", "Built-in integrated rechargeable Li-ion battery"),
    ("磁吸接口", "magnetic pogo-pin dock"),
    ("注: Apple HomeKit 固件于 2021 上半年获得官方认证推送", "Note: Apple HomeKit firmware received official certification in H1 2021"),
    ("净圆柱体", "net cylinder body"),
    ("内置锂聚合物可充电电池", "Built-in rechargeable Li-Po battery"),
    ("同轴微型行星齿轮箱", "coaxial micro planetary gearbox"),
    ("无极适配", "stepless direct fit"),
    ("一次性锂电池", "non-rechargeable CR123A lithium batteries"),
    ("待核", "Pending verification"),
    ("未获取", "Not available"),
    ("官方一手", "Official First-Party"),
    ("官方资料", "Official Documentation"),
    ("二手参考", "Secondary Reference"),
    ("工程假设", "Engineering Hypothesis"),
]

for src, dst in replacements:
    c = c.replace(src, dst)

# Find if any other CJK remains
cjk_pattern = re.compile(r'[\u4e00-\u9fff]')
cjk_found = cjk_pattern.findall(c)
if cjk_found:
    print(f"Remaining CJK chars: {set(cjk_found)}")
else:
    print("Zero CJK characters left in en/competitors-timeline.md!")

with open('content/pages/en/competitors-timeline.md', 'w', encoding='utf-8') as fp:
    fp.write(c)

