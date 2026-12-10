# Fix torque-current-estimate.md in both zh and en
def fix_torque(path, is_zh=True):
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    if is_zh:
        # Replace raw LaTeX blocks with clean semantic HTML & textual definitions
        old_block = """<p style="font-size: 0.88rem; color: #334155; line-height: 1.6;">
机械角速度定义：$$\\omega = \\frac{2\\pi \\cdot n}{60} \\approx 0.10472 \\cdot n \\quad (\\text{rad/s})$$<br/>
机械输出功率：$$P_{\\text{mech}} = T \\cdot \\omega = T \\cdot \\frac{2\\pi \\cdot n}{60} \\quad (\\text{W})$$<br/>
电机输入电气功率：$$P_{\\text{elec}} = \\frac{P_{\\text{mech}}}{\\eta_{\\text{total}}} = \\frac{T \\cdot \\frac{2\\pi \\cdot n}{60}}{\\eta_{\\text{total}}} \\quad (\\text{W})$$<br/>
系统工作电流估算：$$I_{\\text{est}} = \\frac{P_{\\text{elec}}}{V_{\\text{bat}}} = \\frac{T \\cdot 2\\pi \\cdot n}{60 \\cdot \\eta_{\\text{total}} \\cdot V_{\\text{bat}}} \\quad (\\text{A})$$
</p>
<div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 12px 14px; margin-top: 10px; font-size: 0.84rem; color: #475569;">
<b>基准工程假设参数：</b><br/>
1. 供电电压基准：$$V_{\\text{bat}} = 3.7\\,\\text{V}$$（标称锂聚合物或 18650/14500 锂电池带载中值平台）。<br/>
2. 综合动力总成效率：$$\\eta_{\\text{total}} = 35\\%$$（包含有刷/无刷电机自身电磁效率约 60% 与多级微型行星/正齿轮减速箱机械传动效率约 58%，即 0.60 &times; 0.58 &approx; 0.35）。<br/>
3. 可信度定级：<b>全量标定为 Tier D 级（工程假设）</b>。引用来源卡：<a href="/zh/sources/src-current-estimate-formula" style="color: #2563eb; text-decoration: underline;">src-current-estimate-formula ↗</a>。
</div>"""

        new_block = """<div style="font-size: 0.88rem; color: #334155; line-height: 1.8; background: #ffffff; padding: 16px; border-radius: 6px; border: 1px solid #cbd5e1; margin-bottom: 14px;">
  <p style="margin: 0 0 10px;"><b>1. 机械角速度定义：</b><br/>
    <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">&omega; = (2&pi; &times; n) / 60 &asymp; 0.10472 &times; n (rad/s)</code><br/>
    <span style="font-size: 0.82rem; color: #64748b;">其中 n 为末级输出轴转速 (rpm)。示例代入：当 n = 10 rpm 时，&omega; = 2 &times; 3.1415926 &times; 10 / 60 &asymp; 1.0472 rad/s。</span>
  </p>
  <p style="margin: 0 0 10px;"><b>2. 机械输出功率：</b><br/>
    <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>mech</sub> = T &times; &omega; = T &times; (2&pi; &times; n / 60) (W)</code><br/>
    <span style="font-size: 0.82rem; color: #64748b;">其中 T 为输出扭矩 (N&middot;m)。示例代入：当 T = 1.2 N&middot;m、n = 10 rpm 时，P<sub>mech</sub> = 1.2 &times; 1.0472 &asymp; 1.2566 W。</span>
  </p>
  <p style="margin: 0 0 10px;"><b>3. 电机输入电气功率：</b><br/>
    <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>elec</sub> = P<sub>mech</sub> / &eta;<sub>total</sub> (W)</code><br/>
    <span style="font-size: 0.82rem; color: #64748b;">其中 &eta;<sub>total</sub> 为电机与齿轮箱综合传动效率（设计建议取基准 35% 即 0.35）。P<sub>elec</sub> = 1.2566 / 0.35 &asymp; 3.590 W。</span>
  </p>
  <p style="margin: 0;"><b>4. 系统工作电流估算：</b><br/>
    <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">I<sub>est</sub> = P<sub>elec</sub> / V<sub>bat</sub> = (T &times; 2&pi; &times; n) / (60 &times; &eta;<sub>total</sub> &times; V<sub>bat</sub>) (A)</code><br/>
    <span style="font-size: 0.82rem; color: #64748b;">其中 V<sub>bat</sub> 为锂电池工作电压平台（基准 3.7 V）。代入计算：I<sub>est</sub> = 3.590 W / 3.7 V &asymp; 0.970 A (约 0.97 A)。</span>
  </p>
</div>
<div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 12px 14px; margin-top: 10px; font-size: 0.84rem; color: #475569;">
<b>基准工程假设参数：</b><br/>
1. 供电电压基准：<code>V<sub>bat</sub> = 3.7 V</code>（标称锂聚合物或 18650/14500 锂电池带载中值平台）。<br/>
2. 综合动力总成效率：<code>&eta;<sub>total</sub> = 35%</code>（包含电机电磁效率约 60% 与减速箱传动效率约 58%，即 0.60 &times; 0.58 &asymp; 0.35）。<br/>
3. 可信度定级：<b>全量标定为工程假设（原 Tier D 级）</b>。
</div>"""
        c = c.replace(old_block, new_block)
    else:
        # En version
        c = c.replace('\\omega', '&omega;')
        c = c.replace('\\approx', '&asymp;')
        c = c.replace('\\pi', '&pi;')
        c = c.replace('\\cdot', '&times;')

    with open(path, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print(f"Fixed {path}")

fix_torque('content/pages/zh/torque-current-estimate.md', is_zh=True)

# Also check design-guide.md
for p in ['content/pages/zh/design-guide.md', 'content/pages/en/design-guide.md']:
    with open(p, 'r', encoding='utf-8') as fp:
        content = fp.read()
    content = content.replace('\\omega', '&omega;')
    content = content.replace('\\pi', '&pi;')
    content = content.replace('\\approx', '&asymp;')
    with open(p, 'w', encoding='utf-8') as fp:
        fp.write(content)
    print(f"Cleaned {p}")

