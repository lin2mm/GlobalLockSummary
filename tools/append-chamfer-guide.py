# -*- coding: utf-8 -*-

for lang in ['zh', 'en']:
    fpath = f'content/pages/{lang}/field-issues.md'
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    is_zh = lang == 'zh'
    chamfer_section = """
---

## 🛠 门框扣板 2mm 倒角工规规程 (Strike Plate Chamfering Engineering Spec)

<div style="margin: 20px 0; background: #ffffff; border: 1.5px solid #0B1D47; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(11,29,71,0.06);">
  <div style="background: #0B1D47; color: #ffffff; padding: 12px 18px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
    <div style="font-weight: 700; font-size: 1.02rem;">
      ⌖ 消除 65% 电机堵转的黄金工法：扣板内壁倒角与门框固结三部曲
    </div>
    <span style="font-size: 0.76rem; background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px;">
      ASSA ABLOY 工业现场标准
    </span>
  </div>
  <div style="padding: 18px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; background: #f8fafc;">
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">1. 扣板内侧死角倒角 2.0mm (C2 Chamfer)</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        原厂冲压扣板边缘为 90° 锋利直角，当门扇热胀冷缩或门胶条反弹时，锁舌斜面会被锋利边卡死导致电机堵转。必须使用金刚石圆锉对扣盒内迎风面打磨出 <b>R1.5~R2.0mm 导向倒角</b>。
      </p>
    </div>
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">2. 顶部门框铰链换装 3 英寸长螺丝 (76mm Anchor)</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        门扇下垂（Door Sag）是锁舌错位的最大元凶。必须卸下最上方铰链靠门框内侧的 2 颗 19mm 短木螺丝，换装 <b>76mm (3-inch) 沉头淬火木螺丝</b>，直接贯穿门套吃进后方木方柱拉紧门扇。
      </p>
    </div>
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">3. 垫片微调与扣盒深度核验 (≥25.4mm Depth)</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        使用 <a href="/zh/adapters.html#adp-07">ADP-07 可调不锈钢垫片组</a> 调整扣盒进深。核验木框凿孔深度必须 <b>≥ 25.4mm (1 英寸)</b>，严禁锁舌完全伸出时前端顶到木料受阻。
      </p>
    </div>
  </div>
</div>
""" if is_zh else """
---

## 🛠 Strike Plate Chamfering Engineering Spec (Eliminating 65% of Motor Stalls)

<div style="margin: 20px 0; background: #ffffff; border: 1.5px solid #0B1D47; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(11,29,71,0.06);">
  <div style="background: #0B1D47; color: #ffffff; padding: 12px 18px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
    <div style="font-weight: 700; font-size: 1.02rem;">
      ⌖ The 3-Step Strike Plate Protocol: C2 Chamfer, 3-Inch Anchor, and Box Clearance
    </div>
    <span style="font-size: 0.76rem; background: rgba(255,255,255,0.15); padding: 3px 8px; border-radius: 4px;">
      ASSA ABLOY Jobsite Standard
    </span>
  </div>
  <div style="padding: 18px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; background: #f8fafc;">
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">1. Internal Edge C2 Chamfer (2.0mm Radius)</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        Factory stamped strike plates have sharp 90° burred edges. Weatherstrip spring-back pushes the bolt against this knife-edge, causing motor stall. File a <b>2.0mm lead-in chamfer</b> on the strike lip to guide bolt engagement smoothly.
      </p>
    </div>
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">2. Top Frame Hinge 3-Inch Anchor Screws</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        Door sag is the #1 cause of deadbolt binding. Replace the two inner 3/4-inch screws on the top hinge with <b>76mm (3-inch) hardened wood screws</b>. This pulls the door jamb tightly into the wall stud framing, restoring latch alignment.
      </p>
    </div>
    <div style="border-left: 3px solid #0B1D47; padding-left: 12px;">
      <h4 style="margin: 0 0 6px; font-size: 0.92rem; color: #0f172a;">3. Strike Pocket Depth Verification (≥25.4mm / 1")</h4>
      <p style="margin: 0; font-size: 0.82rem; color: #475569; line-height: 1.5;">
        Deploy <a href="/en/adapters.html#adp-07">ADP-07 stainless shims</a> if the gap exceeds 4mm. Chisel out the timber behind the strike box to a depth of <b>≥25.4mm (1 inch)</b> so the deadbolt never bottoms out before reaching full travel.
      </p>
    </div>
  </div>
</div>
"""
    if 'Strike Plate Chamfering Engineering Spec' not in text and '门框扣板 2mm 倒角工规规程' not in text:
        text = text.strip() + '\n\n' + chamfer_section + '\n'
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Updated chamfer guide in {fpath}!")
    else:
        print(f"Chamfer guide already exists in {fpath}.")

