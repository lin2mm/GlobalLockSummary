import re

def fix_page(path, is_zh=True):
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    # Find the container with +---
    start_str = '<div style="background: #0f172a; color: #38bdf8;'
    end_str = '</div>'

    start_idx = c.find(start_str)
    if start_idx == -1:
        print("not found start_str")
        return
    end_idx = c.find(end_str, start_idx) + len(end_str)

    if is_zh:
        svg_replacement = """<!-- 多点锁时序自适应 SVG 流程图 (P3 改造) -->
<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 20px; text-align: center;">
  <svg viewBox="0 0 760 140" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>多点联动锁动作时序流程图</title>
    <desc>展示多点联动锁从合上门扇、人工抬把手到位、电机驱动锁芯锁闭到多维传感器联合状态判定的五个中性步骤</desc>
    <!-- 步骤 1 -->
    <rect x="10" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="75" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">步骤 1</text>
    <text x="75" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">门扇合上</text>
    <line x1="140" y1="65" x2="160" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- 步骤 2 -->
    <rect x="160" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="225" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">步骤 2</text>
    <text x="225" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">用户抬起把手</text>
    <line x1="290" y1="65" x2="310" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- 步骤 3 -->
    <rect x="310" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="375" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">步骤 3</text>
    <text x="375" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">电机转动锁芯</text>
    <line x1="440" y1="65" x2="460" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- 步骤 4 -->
    <rect x="460" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="525" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">步骤 4</text>
    <text x="525" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">主锁舌伸出锁定</text>
    <line x1="590" y1="65" x2="610" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- 步骤 5 -->
    <rect x="610" y="30" width="140" height="70" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="680" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">步骤 5</text>
    <text x="680" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e40af">多维证据状态判定</text>
  </svg>
</div>

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 14px 18px; margin-bottom: 24px;">
  <h4 style="margin: 0 0 10px; font-size: 0.95rem; color: #0f172a;">多点联动锁动作时序中性说明</h4>
  <ol style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #334155; line-height: 1.7;">
    <li><b>门扇合上：</b>斜舌弹入门框扣板，门扇完成初步靠拢定位。</li>
    <li><b>用户抬起把手：</b>人手提供充沛机械做功，带动连杆驱动上下多个副锁点（蘑菇头/钩舌）滑入扣槽就位。</li>
    <li><b>电机转动锁芯：</b>后装智能锁电机旋转锁芯凸轮，拨动主锁舌并阻止连杆反退。</li>
    <li><b>主锁舌伸出：</b>主锁舌完全滑入中央扣盒口袋，门处于物理锁定状态。</li>
    <li><b>多维证据联合判定：</b>锁闭状态判定需要多维传感器输入支持，<b>单个扣盒传感不能证明所有副锁点已全部锁闭到位</b>。</li>
  </ol>
</div>"""
    else:
        svg_replacement = """<!-- Multipoint Kinematic Sequence SVG Flowchart (P3) -->
<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 20px; text-align: center;">
  <svg viewBox="0 0 760 140" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>Multipoint Lock Kinematic Sequence Flowchart</title>
    <desc>Five-stage operational sequence for multipoint locks: door closure, manual handle lift, motor rotation, deadbolt extension, and multi-sensor state confirmation.</desc>
    <!-- Step 1 -->
    <rect x="10" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="75" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 1</text>
    <text x="75" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Door Closure</text>
    <line x1="140" y1="65" x2="160" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 2 -->
    <rect x="160" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="225" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 2</text>
    <text x="225" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Manual Lift</text>
    <line x1="290" y1="65" x2="310" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 3 -->
    <rect x="310" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="375" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 3</text>
    <text x="375" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Motor Turn</text>
    <line x1="440" y1="65" x2="460" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 4 -->
    <rect x="460" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="525" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 4</text>
    <text x="525" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Bolt Extension</text>
    <line x1="590" y1="65" x2="610" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 5 -->
    <rect x="610" y="30" width="140" height="70" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="680" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">Step 5</text>
    <text x="680" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e40af">Multi-Sensor Check</text>
  </svg>
</div>

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 14px 18px; margin-bottom: 24px;">
  <h4 style="margin: 0 0 10px; font-size: 0.95rem; color: #0f172a;">Multipoint Operational Sequence Neutral Guide</h4>
  <ol style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #334155; line-height: 1.7;">
    <li><b>Door Closure:</b> Latch engages strike plate to align leaf.</li>
    <li><b>Manual Handle Lift:</b> Human work throws secondary rollers/hooks along the door edge.</li>
    <li><b>Motor Drive:</b> Smart actuator turns cylinder cam, blocking transmission rods from reversing.</li>
    <li><b>Deadbolt Extension:</b> Central deadbolt penetrates frame strike pocket.</li>
    <li><b>Multi-Sensor State Assertion:</b> Secure locking assertion requires multiple sensor inputs; <b>a single strike sensor cannot verify that auxiliary locking points are fully engaged</b>.</li>
  </ol>
</div>"""

    c = c[:start_idx] + svg_replacement + c[end_idx:]
    with open(path, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print(f"Replaced ASCII block in {path}")

fix_page('content/pages/zh/multipoint-locks.md', is_zh=True)
fix_page('content/pages/en/multipoint-locks.md', is_zh=False)
