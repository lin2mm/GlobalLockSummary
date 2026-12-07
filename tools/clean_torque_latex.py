import re

def clean_file(path, is_zh=True):
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    # Find the block between <h2 id="derivation-formula"> and <h2 id="model-calculation-table">
    start_str = 'id="derivation-formula"'
    end_str = 'id="model-calculation-table"'

    idx1 = c.find(start_str)
    idx2 = c.find(end_str)

    if idx1 == -1 or idx2 == -1:
        print("Markers not found in", path)
        return

    if is_zh:
        replacement = """id="derivation-formula">1. 动力学理论推导公式与基准假设</h2>

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">核心推导模型</h3>
  <div style="font-size: 0.88rem; color: #334155; line-height: 1.8; background: #ffffff; padding: 16px; border-radius: 6px; border: 1px solid #cbd5e1; margin-bottom: 14px;">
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
    3. 可信度定级：<b>全量标定为工程假设</b>。
  </div>
</div>

<h2 """
    else:
        replacement = """id="derivation-formula">1. Powertrain Kinematics &amp; Baseline Assumptions</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">Analytical Derivation</h3>
  <div style="font-size: 0.88rem; color: #334155; line-height: 1.8; background: #ffffff; padding: 16px; border-radius: 6px; border: 1px solid #cbd5e1; margin-bottom: 14px;">
    <p style="margin: 0 0 10px;"><b>1. Angular Velocity:</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">&omega; = (2&pi; &times; n) / 60 &asymp; 0.10472 &times; n (rad/s)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">Where n is output shaft rotation speed in rpm. Example: at n = 10 rpm, &omega; = 2 &times; 3.1415926 &times; 10 / 60 &asymp; 1.0472 rad/s.</span>
    </p>
    <p style="margin: 0 0 10px;"><b>2. Mechanical Output Power:</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>mech</sub> = T &times; &omega; = T &times; (2&pi; &times; n / 60) (W)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">Where T is output torque in N&middot;m. Example: at T = 1.2 N&middot;m, n = 10 rpm, P<sub>mech</sub> &asymp; 1.2566 W.</span>
    </p>
    <p style="margin: 0 0 10px;"><b>3. Motor Input Electrical Power:</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>elec</sub> = P<sub>mech</sub> / &eta;<sub>total</sub> (W)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">Where &eta;<sub>total</sub> is combined powertrain efficiency (assumed 35%). P<sub>elec</sub> = 1.2566 / 0.35 &asymp; 3.590 W.</span>
    </p>
    <p style="margin: 0;"><b>4. System Operating Current:</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">I<sub>est</sub> = P<sub>elec</sub> / V<sub>bat</sub> = (T &times; 2&pi; &times; n) / (60 &times; &eta;<sub>total</sub> &times; V<sub>bat</sub>) (A)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">Where V<sub>bat</sub> is loaded battery voltage (3.7 V baseline). Result: I<sub>est</sub> = 3.590 W / 3.7 V &asymp; 0.970 A (~0.97 A).</span>
    </p>
  </div>
  <div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 12px 14px; margin-top: 10px; font-size: 0.84rem; color: #475569;">
    <b>Baseline Engineering Assumptions:</b><br/>
    1. Battery Voltage Baseline: <code>V<sub>bat</sub> = 3.7 V</code> (nominal Li-ion/18650 loaded plateau).<br/>
    2. Powertrain Efficiency: <code>&eta;<sub>total</sub> = 35%</code> (motor 60% &times; multi-stage planetary gearbox 58% &asymp; 35%).<br/>
    3. Confidence Rating: <b>Engineering Hypothesis</b>.
  </div>
</div>

<h2 """

    c = c[:idx1] + replacement + c[idx2:]
    with open(path, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("Replaced LaTeX cleanly in", path)

clean_file('content/pages/zh/torque-current-estimate.md', is_zh=True)
clean_file('content/pages/en/torque-current-estimate.md', is_zh=False)
