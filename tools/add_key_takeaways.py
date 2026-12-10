import glob

takeaways = {
    "competitors.md": {
        "zh": "【本页重点】：掌握全球 8 大标杆品牌代际演进与结构选型，重点对比免换芯夹钥匙与换专用锁芯的工程利弊。",
        "en": "[Key Takeaway]: Evaluate generational evolution across 8 premier brands, focusing on key-turn vs dedicated cylinder retrofit trade-offs."
    },
    "competitors-timeline.md": {
        "zh": "【本页重点】：核实初代至今每代智能锁的上市年月与一手来源，欧标与北美呆锁分区归档，拒绝无依据推断。",
        "en": "[Key Takeaway]: Trace verified launch dates from first-generation to flagships, maintaining strict separation between Euro profile and US deadbolts."
    },
    "competitor-reviews.md": {
        "zh": "【本页重点】：汇编 15 篇海内外独立评测与认证档案，只作多源工程线索与实测差异比对，不作官方规格基准。",
        "en": "[Key Takeaway]: Curated index of 15 external teardowns and lab audits for multi-source triangulation, never as certified official specifications."
    },
    "market-signals.md": {
        "zh": "【本页重点】：客观呈现品牌官方披露的营收增长与欧洲市场测算信号，不设主观营收排名，不推算未披露数据。",
        "en": "[Key Takeaway]: Review verified enterprise scale signals and European macroeconomic estimates without conjectural rankings."
    },
    "design-guide.md": {
        "zh": "【本页重点】：确立欧标、美标、日标三大主流锁体改装判定逻辑，坚决避开英式 5 拨杆与防火逃生门排他红线。",
        "en": "[Key Takeaway]: Establish retrofit feasibility rules across Euro, US, and Japanese locks while avoiding non-retrofit fire and egress exclusions."
    },
    "dimension-reference.md": {
        "zh": "【本页重点】：掌握锁芯外凸量、背距与门缝间隙三大核心安装包络公差，防止内旋钮打到门框或执手干涉。",
        "en": "[Key Takeaway]: Verify cylinder projection, backset PZ, and frame rebate clearances to prevent frame strikes and handle clashes."
    },
    "torque-current-estimate.md": {
        "zh": "【本页重点】：建立电机在不同电池电压下的转速-扭矩-电流推导模型，预留足够过载储备以防门扇形变卡死。",
        "en": "[Key Takeaway]: Build motor speed-torque-current estimation models to ensure sufficient torque headroom against door warping."
    },
    "state-sensing.md": {
        "zh": "【本页重点】：根据门缝间隙选择门磁霍尔或陀螺仪姿态算法，杜绝假锁或虚掩上锁的安全误判隐患。",
        "en": "[Key Takeaway]: Select door position sensors and inertial algorithms based on door gap tolerances to eliminate false lock confirmations."
    },
    "drive-protection.md": {
        "zh": "【本页重点】：落实 Kelvin 四线电流采样与硬件过流快速切断，严格遵守欧标逃生与防火门不可破坏合规准则。",
        "en": "[Key Takeaway]: Implement Kelvin current sensing and hardware latch shutoff while strictly complying with emergency egress and fire standards."
    },
    "open-items.md": {
        "zh": "【本页重点】：实录全站尚待实验室验证与现场测定的开放线索，推动后装智能锁工程参数持续严谨闭环。",
        "en": "[Key Takeaway]: Maintain an open audit of unverified technical items and field tolerances to sustain rigorous engineering accuracy."
    },
    "data.md": {
        "zh": "【本页重点】：提供全站开源机读 JSON 数据镜像与 CSV 模板下载，支持自动化流水线导入与离线工程评估。",
        "en": "[Key Takeaway]: Access machine-readable JSON mirrors and CSV templates for automated pipelines and offline engineering evaluation."
    },
    "site-map.md": {
        "zh": "【本页重点】：一览从 L0 入口到 L3 数据资产的全站四级知识拓扑，清晰遵循智能锁研发 7 步标准闭环路径。",
        "en": "[Key Takeaway]: Explore the 4-level knowledge architecture from L0 root to L3 data assets across the 7-step design pipeline."
    }
}

for fname, d in takeaways.items():
    for lang in ['zh', 'en']:
        p = f'content/pages/{lang}/{fname}'
        try:
            with open(p, 'r', encoding='utf-8') as f:
                c = f.read()
            text = d[lang]
            box = f'''<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  {text}
</div>

'''
            if 'page-key-takeaway' not in c:
                # insert right after overview-header div or top nav
                idx = c.find('</div>\n\n<h2')
                if idx != -1:
                    c = c[:idx+8] + box + c[idx+8:]
                else:
                    idx2 = c.find('</div>\n\n')
                    if idx2 != -1:
                        c = c[:idx2+8] + box + c[idx2+8:]
                    else:
                        c += '\n\n' + box
                with open(p, 'w', encoding='utf-8') as f:
                    f.write(c)
                print(f"Added key takeaway to {p}")
        except FileNotFoundError:
            pass

print("Added key takeaways across core pages!")
