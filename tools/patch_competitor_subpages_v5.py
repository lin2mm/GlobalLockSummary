import glob

subpages_info = {
    "competitors-nuki-smart-lock-ultra.md": {
        "box_zh": [
            "Nuki Smart Lock Ultra 主机 (Ø58mm 圆柱体)",
            "专配 Universal Modular Cylinder 模组化微型欧标锁芯套件",
            "专用磁吸充电线缆 (USB-C 接口)",
            "固定安装底板与六角扳手",
            "锁芯加长调节垫片 (支持内外部不同门厚)"
        ],
        "box_en": [
            "Nuki Smart Lock Ultra Chassis (Ø58mm cylinder)",
            "Dedicated Universal Modular Cylinder retrofit kit",
            "Magnetic charging cable (USB-C dock)",
            "Mounting backplate & Allen key",
            "Cylinder extension spacers (for varied door thicknesses)"
        ],
        "mount_zh": "更换专用微型欧标锁芯 (随附 Universal Cylinder，必须拆下原有锁芯替换)",
        "mount_en": "Replaces cylinder with custom Universal Modular Cylinder (original cylinder must be removed)"
    },
    "competitors-tedee-pro.md": {
        "box_zh": [
            "Tedee PRO 全金属机身总成 (Ø45mm)",
            "磁吸微型充电线缆",
            "六角安装扳手 (用于固定紧固顶丝)",
            "原装快速入门指南与激活密钥卡"
        ],
        "box_en": [
            "Tedee PRO all-metal chassis (Ø45mm)",
            "Magnetic micro-dock charging cable",
            "Allen key (for locking set screws)",
            "Quick start guide & activation QR card"
        ],
        "mount_zh": "更换专用 GERDA 模组化欧标/瑞士锁芯，或选配转接件夹持原锁轴",
        "mount_en": "Replaces cylinder with dedicated GERDA modular cylinder, or uses optional adapter shaft"
    },
    "competitors-yale-linus-l2.md": {
        "box_zh": [
            "Yale Linus L2 纵向铝合金锁具主体",
            "专属可充放电双电芯锂电池包 (USB-C 充电)",
            "欧标锁芯快装底板 (螺栓夹持与背胶双模式)",
            "Yale Dot NFC 近场感应标签",
            "机械轴心适配件与固定螺丝包"
        ],
        "box_en": [
            "Yale Linus L2 vertical aluminum chassis",
            "Dedicated rechargeable Li-ion battery pack (USB-C)",
            "Quick-mount Euro backplate (clamp and adhesive dual mode)",
            "Yale Dot NFC credential token",
            "Drive spindle adapter sleeves and mounting screws"
        ],
        "mount_zh": "保留原欧标锁芯，夹持原有物理钥匙柄 (需锁芯内侧凸出 ≥ 3mm 时螺丝紧固)",
        "mount_en": "Key-turn retrofit over existing Euro key (clamp fastening requires ≥3mm projection)"
    },
    "competitors-danalock-v3.md": {
        "box_zh": [
            "Danalock V3 圆柱机身总成",
            "4 节 CR123A 一次性 3V 锂原电池",
            "三种不同规格的金属连接转接板与驱动拨片",
            "固定螺丝与橡胶避震密封垫"
        ],
        "box_en": [
            "Danalock V3 cylindrical chassis",
            "4x CR123A primary 3V lithium batteries",
            "Three interchangeable metal mounting plates and drive tailpieces",
            "Fastening screws and rubber vibration damper"
        ],
        "mount_zh": "根据地区选用专配锁芯或转接板，支持欧标钥匙夹持或美标尾轴直驱",
        "mount_en": "Region-specific mounting with modular cylinders, Euro key-turn or US tailpiece direct drive"
    }
}

for fname, d in subpages_info.items():
    for lang in ['zh', 'en']:
        p = f'content/pages/{lang}/{fname}'
        try:
            with open(p, 'r', encoding='utf-8') as f:
                c = f.read()
            
            box_items = d['box_zh'] if lang == 'zh' else d['box_en']
            box_html = "".join(f"<li>{item}</li>" for item in box_items)
            mount_desc = d['mount_zh'] if lang == 'zh' else d['mount_en']

            addition = f'''<h2 id="installation-and-accessories">{'2. 安装方式与原厂配件清单' if lang == 'zh' else '2. Installation Mechanics & Accessories'}</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <p style="font-size: 0.88rem; color: #1e293b; margin-top: 0; margin-bottom: 10px;">
    <b>{'后装机械方式：' if lang == 'zh' else 'Mounting Mechanics: '}</b>{mount_desc}
  </p>
  <div style="font-size: 0.84rem; font-weight: 700; color: #475569; margin-bottom: 6px;">
    {'📦 官方出厂包装清单 (来源: 官方支持与包装规格说明)：' if lang == 'zh' else '📦 In-the-Box Official Content (Source: Official User Manual):'}
  </div>
  <ul style="font-size: 0.85rem; color: #334155; line-height: 1.7; margin: 0; padding-left: 20px;">
    {box_html}
  </ul>
</div>

<div style="background: #f1f5f9; border: 1px dashed #94a3b8; border-radius: 8px; padding: 16px; margin-bottom: 24px; text-align: center;">
  <span style="font-size: 0.85rem; color: #64748b; font-weight: 600;">
    {'📷 实物照片拍摄：【暂无自有实物照】(严格遵守版权，不转存第三方媒体图片；可查看官方原厂图)' if lang == 'zh' else '📷 Hardware Photography: [No Own Photo Available] (Respecting copyright, no 3rd-party media copied; see official site)'}
  </span>
</div>
'''
            if 'installation-and-accessories' not in c:
                idx = c.find('<h2 id="version-iterations">')
                if idx != -1:
                    c = c[:idx] + addition + c[idx:]
                    with open(p, 'w', encoding='utf-8') as f:
                        f.write(c)
                    print(f"Added accessories and installation to {p}")
        except FileNotFoundError:
            pass

