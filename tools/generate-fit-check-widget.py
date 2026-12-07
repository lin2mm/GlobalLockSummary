# -*- coding: utf-8 -*-

def render_fit_check_widget(fam_id, lang='en'):
    is_zh = lang == 'zh'
    
    # 根据主要锁族定制 3 步自检标准
    if fam_id in ['us-deadbolt', 'us-bored-lever']:
        q1 = ("门扇厚度是否在 35 ~ 45mm 之间 (1-3/8\" 至 1-3/4\")？", "Is your door thickness 35–45mm (1-3/8\" to 1-3/4\")?")
        q2 = ("锁孔中心距 (Backset) 是否为 60mm 或 70mm？", "Is the backset 60mm (2-3/8\") or 70mm (2-3/4\")?")
        q3 = ("手动转动锁舌是否顺畅、关门无侧向死卡？", "Does the deadbolt extend smoothly without binding against the door frame?")
        compat_note = ("100% 完美契合主流后装智能锁 (August / Aqara / SwitchBot)", "100% Native Fit for Retrofit Smart Locks (August / Aqara / SwitchBot)")
        adapter_tip = ("建议选配: ADP-04 (十字/扁条万向阶梯转盘) + ADP-07 (扣板微调垫片)", "Recommended Hardware: ADP-04 (Universal Tailpiece Cam) + ADP-07 (Strike Shims)")
    elif fam_id in ['euro-cylinder-mortise', 'multipoint-upvc']:
        q1 = ("锁芯内侧高出装饰圈高度是否 ≥ 3mm？", "Does the Euro cylinder protrude ≥3mm from the door rose?")
        q2 = ("锁芯是否具备双向应急离合 (外插钥匙内侧钥匙可同转)？", "Does the cylinder have emergency function (operable outside with key inside)?")
        q3 = ("多点联动门抬起把手落锁时阻力是否适中？", "Can the multipoint handle lift smoothly to engage top/bottom bolts?")
        compat_note = ("100% 契合欧标后装智能锁 (Nuki / Tedee / Linus)", "100% Compatible with Euro Retrofit Smart Locks (Nuki / Tedee / Linus)")
        adapter_tip = ("建议选配: ADP-06 (欧标钥匙柄夹持爪) + 若多点下沉选 ADP-09 (助力扭簧)", "Recommended Hardware: ADP-06 (Key Clamp Adapter) + ADP-09 (Pre-load Assist Spring)")
    elif fam_id in ['jp-miwa-case']:
        q1 = ("门锁侧面板刻印是否为 MIWA 13LA / LA·MA / 75PM？", "Is the faceplate stamped MIWA 13LA / LA·MA / 75PM?")
        q2 = ("室内旋钮旋转阻力是否顺滑、无下坠卡顿？", "Does the indoor thumbturn turn smoothly without excessive drag?")
        q3 = ("如为防犯旋钮 (两边有捏合按钮)，是否预备专用捏合爪？", "If equipped with anti-pinch thumbturn, is a pinch chuck adapter prepared?")
        compat_note = ("96% 契合日规智能加装设备 (SwitchBot / SADIOT / Qrio)", "96% Compatible with Japan Retrofit Devices (SwitchBot / SADIOT / Qrio)")
        adapter_tip = ("建议选配: ADP-03 (MIWA B5 斜坡捏合抓手)", "Recommended Hardware: ADP-03 (Sloped Anti-Pinch Turn Gripper)")
    else:
        q1 = ("门厚与锁芯孔位是否符合当地国家机械标准？", "Does the door thickness and bore match standard mechanical specs?")
        q2 = ("原装物理机械钥匙在室外能否顺畅全行程开启？", "Can the original physical key operate full stroke smoothly from outside?")
        q3 = ("室内操作侧是否有足够的旋转与外壳安装净空？", "Is there sufficient indoor clearance for retrofit motor enclosure?")
        compat_note = ("符合标准后装智能锁加装工程规范", "Compliant with Global Retrofit Smart Lock Engineering Standards")
        adapter_tip = ("详情请查阅下方实物安装与改造图谱", "See installation diagrams and adapter specs below")

    t1 = q1[0] if is_zh else q1[1]
    t2 = q2[0] if is_zh else q2[1]
    t3 = q3[0] if is_zh else q3[1]
    c_note = compat_note[0] if is_zh else compat_note[1]
    a_tip = adapter_tip[0] if is_zh else adapter_tip[1]
    header_title = "⚡ 30 秒无损加装兼容性自检" if is_zh else "⚡ 30-Second Retrofit Fit Check"
    sub_title = "购前或研发前 3 步快速核实，避免 90% 的现场卡死与退货" if is_zh else "3-Step Pre-Flight Verification to Eliminate 90% of Jobsite Stalls & RMAs"

    return f"""
<div class="fit-check-widget" style="margin: 20px 0 28px; background: #ffffff; border: 1.5px solid #0B1D47; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(11,29,71,0.06);">
  <div style="background: #0B1D47; color: #ffffff; padding: 10px 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
    <div style="font-weight: 700; font-size: 0.95rem; display: flex; align-items: center; gap: 6px;">
      {header_title}
    </div>
    <span style="font-size: 0.74rem; background: rgba(255,255,255,0.15); padding: 2px 8px; border-radius: 4px; letter-spacing: 0.02em;">
      {sub_title}
    </span>
  </div>
  <div style="padding: 14px 18px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; background: #f8fafc; border-bottom: 1px solid #e2e8f0;">
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">1.</span>
      <span>{t1}</span>
    </div>
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">2.</span>
      <span>{t2}</span>
    </div>
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">3.</span>
      <span>{t3}</span>
    </div>
  </div>
  <div style="padding: 10px 18px; background: #ffffff; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; font-size: 0.82rem;">
    <div style="color: #166534; font-weight: 700; display: flex; align-items: center; gap: 6px;">
      <span>✓</span> {c_note}
    </div>
    <div style="color: #475569; font-size: 0.78rem;">
      <b>{a_tip}</b>
    </div>
  </div>
</div>
"""

print("Defined render_fit_check_widget successfully!")
