import json

# 1. Update sources.json
with open('content/catalog/sources.json', 'r', encoding='utf-8') as fp:
    sources = json.load(fp)

new_sources = [
    {
        "id": "src-ti-drv8213",
        "title": {
            "zh": "德州仪器 TI DRV8213 低压全桥电机驱动芯片数据手册",
            "en": "Texas Instruments DRV8213 Low-Voltage H-Bridge Motor Driver Datasheet"
        },
        "publisher": "Texas Instruments",
        "date": "2023-04",
        "access_date": "2026-03-16",
        "tier": "A",
        "summary": {
            "zh": "详细规定了芯片 1.65V-11V 供电范围、IPROPI 电流镜像比例、内部比较器过流保护逻辑与待机功耗参数。本站用于台架验证方案分析。",
            "en": "Official datasheet detailing 1.65V-11V supply range, IPROPI current sense mirror ratio, internal comparator OCP logic, and standby power metrics."
        },
        "external_url": "https://www.ti.com/product/DRV8213"
    },
    {
        "id": "src-assa-switch-contacts",
        "title": {
            "zh": "ASSA ABLOY 门锁监控微动开关与机械触点技术规范",
            "en": "ASSA ABLOY Architectural Lock Monitoring Microswitch & Contact Specifications"
        },
        "publisher": "ASSA ABLOY Group",
        "date": "2022-09",
        "access_date": "2026-03-16",
        "tier": "A",
        "summary": {
            "zh": "详细阐述了商用插芯锁扣盒与方舌行程监控微动开关的物理布局、弹片行程与四态电阻监控电气接线方法。",
            "en": "Architectural documentation outlining physical placement of microswitches inside strike boxes, deadbolt trip travel, and 4-state monitored wiring."
        },
        "external_url": "https://www.assaabloy.com/"
    },
    {
        "id": "src-interlink-fsr400",
        "title": {
            "zh": "Interlink Electronics FSR 400 系列力敏电阻技术手册",
            "en": "Interlink Electronics FSR 400 Series Force Sensing Resistor Data Sheet"
        },
        "publisher": "Interlink Electronics",
        "date": "2021-05",
        "access_date": "2026-03-16",
        "tier": "A",
        "summary": {
            "zh": "提供了 0.2N 至 20N 动态按压力范围下的阻抗响应曲线、0.3mm 超薄外形尺寸与温湿度漂移特性，用于扣盒受压评估。",
            "en": "Specifies resistance response curve from 0.2N to 20N, 0.3mm ultra-thin geometry, and temperature/humidity drift characteristics for strike pockets."
        },
        "external_url": "https://www.interlinkelectronics.com/fsr-400"
    },
    {
        "id": "src-ti-ldc0851",
        "title": {
            "zh": "德州仪器 TI LDC0851 微功耗差分电感式接近开关数据手册",
            "en": "Texas Instruments LDC0851 Differential Inductive Switch Datasheet"
        },
        "publisher": "Texas Instruments",
        "date": "2019-11",
        "access_date": "2026-03-16",
        "tier": "A",
        "summary": {
            "zh": "详细规定了差分微型电感线圈在检测金属目标接近时的阈值公差、占空比脉冲采样功耗与温漂抗扰性。",
            "en": "Specifies threshold tolerances, pulsed duty-cycle power consumption, and thermal stability for inductive proximity metal target detection."
        },
        "external_url": "https://www.ti.com/product/LDC0851"
    },
    {
        "id": "src-omron-d2hw",
        "title": {
            "zh": "欧姆龙 Omron D2HW 密封型超微型微动开关规格书",
            "en": "Omron D2HW Sealed Ultra-Subminiature Basic Switch Datasheet"
        },
        "publisher": "Omron Electronic Components",
        "date": "2022-03",
        "access_date": "2026-03-16",
        "tier": "A",
        "summary": {
            "zh": "具备 IP67 工业级密封、滑动触点结构与极小外形尺寸，是门锁及门框扣盒恶劣粉尘水汽工况下的高可靠触点候选。",
            "en": "IP67 sealed subminiature switch featuring sliding twin crossbar contacts and debris tolerance for harsh door rebate environments."
        },
        "external_url": "https://components.omron.com/us-en/products/switches/D2HW"
    },
    {
        "id": "src-ttlock-api",
        "title": {
            "zh": "TTLock (通通锁) 开放平台开放接口与系统技术白皮书",
            "en": "TTLock Open Platform API & Wireless Protocol Specifications"
        },
        "publisher": "TTLock Open Platform",
        "date": "2023-08",
        "access_date": "2026-03-16",
        "tier": "B",
        "summary": {
            "zh": "阐述了出海智能门锁常见的 BLE 近场广播数据帧格式、AES 动态加密协议、电池电量上报与锁舌状态监控接口定义。",
            "en": "Public platform documentation detailing BLE broadcast frame layouts, AES dynamic encryption, battery payload formats, and bolt state interfaces."
        },
        "external_url": "https://open.ttlock.com/"
    },
    {
        "id": "src-august-spec",
        "title": {
            "zh": "August Wi-Fi Smart Lock 官方设计说明与技术规格",
            "en": "August Wi-Fi Smart Lock Technical Specifications & Installation Architecture"
        },
        "publisher": "August Home Inc. (ASSA ABLOY)",
        "date": "2022-07",
        "access_date": "2026-03-16",
        "tier": "B",
        "summary": {
            "zh": "详细展示了北美单缸插销锁（Deadbolt）尾轴卡扣、DoorSense 磁吸门位传感器与内侧旋钮电机加装接口的物理方案。",
            "en": "Manufacturer specifications documenting deadbolt tailpiece adapters, DoorSense magnetic door position sensing, and thumbturn retrofit architecture."
        },
        "external_url": "https://august.com/"
    }
]

existing_src_ids = {x['id'] for x in sources}
for ns in new_sources:
    if ns['id'] not in existing_src_ids:
        sources.append(ns)

with open('content/catalog/sources.json', 'w', encoding='utf-8') as fp:
    json.dump(sources, fp, indent=2, ensure_ascii=False)
print("Updated content/catalog/sources.json with new sources!")

# 2. Update facts.json
with open('content/catalog/facts.json', 'r', encoding='utf-8') as fp:
    facts = json.load(fp)

new_facts = [
    {
        "fact_id": "fact-sensing-truth-table-4d",
        "topic": "state_sensing",
        "name": {
            "zh": "四维状态真值表与已锁判定逻辑",
            "en": "4D State Truth Table & Locking Logic"
        },
        "value": "必须同时满足输出轴到位、关门、完全入扣且多点锁就绪",
        "unit": "真值判定准则",
        "condition": {
            "zh": "面向后装智能门锁状态感知（工程假设）",
            "en": "Retrofit smart lock state estimation (engineering hypothesis)"
        },
        "tier": "D",
        "source_id": "src-assa-switch-contacts",
        "family_ids": ["euro-cylinder-mortise", "multipoint-upvc"],
        "page_path": "/zh/state-sensing",
        "page_path_en": "/en/state-sensing",
        "anchor": "truth-table",
        "image": "/assets/img/gallery/eu-19_real.jpg"
    },
    {
        "fact_id": "fact-sensing-resistor-4state",
        "topic": "state_sensing",
        "name": {
            "zh": "扣盒四态电阻编码防破坏监控原则",
            "en": "4-State Resistor Coding Tamper-Proof Principles"
        },
        "value": "通过串并联基准电阻区分闭合、断开、断线与短路",
        "unit": "设计原则",
        "condition": {
            "zh": "门框扣盒线路安全监控（工程假设）",
            "en": "Strike pocket line supervision (engineering hypothesis)"
        },
        "tier": "D",
        "source_id": "src-assa-switch-contacts",
        "family_ids": ["euro-cylinder-mortise"],
        "page_path": "/zh/state-sensing",
        "page_path_en": "/en/state-sensing",
        "anchor": "resistor-coding",
        "image": "/assets/img/gallery/eu-19_real.jpg"
    },
    {
        "fact_id": "fact-frame-module-power-method",
        "topic": "frame_module",
        "name": {
            "zh": "门框独立传感模块微瓦功耗估算模型",
            "en": "Frame Sensing Module Microwatt Power Budget Methodology"
        },
        "value": "Q_day = I_sleep*24h + N_events*(I_sense*t_sense + I_tx*t_tx)",
        "unit": "计算模板",
        "condition": {
            "zh": "原电池纽扣电池独立供电（工程假设，占位值待台架实测）",
            "en": "Primary coin cell power (engineering hypothesis, bench data pending)"
        },
        "tier": "D",
        "source_id": "src-current-estimate-formula",
        "family_ids": ["euro-cylinder-mortise"],
        "page_path": "/zh/frame-module",
        "page_path_en": "/en/frame-module",
        "anchor": "power-budget",
        "image": "/assets/img/gallery/eu-19_real.jpg"
    },
    {
        "fact_id": "fact-drive-protection-drv8213-candidate",
        "topic": "drive_protection",
        "name": {
            "zh": "TI DRV8213 电机驱动芯片台架实验候选",
            "en": "TI DRV8213 Motor Driver Test-Bench Evaluation Candidate"
        },
        "value": "1.65V-11V 供电，集成 IPROPI 电流镜像与比较器停机锁存",
        "unit": "芯片技术参数",
        "condition": {
            "zh": "实验室测试台架候选评估（明确声明不构成投板生产批准）",
            "en": "Laboratory test bench candidate only (strictly not approved for production tape-out)"
        },
        "tier": "D",
        "source_id": "src-ti-drv8213",
        "family_ids": ["euro-cylinder-mortise"],
        "page_path": "/zh/drive-protection",
        "page_path_en": "/en/drive-protection",
        "anchor": "bench-candidate",
        "image": "/assets/img/gallery/eu-19_real.jpg"
    }
]

existing_fact_ids = {x['fact_id'] for x in facts}
for nf in new_facts:
    if nf['fact_id'] not in existing_fact_ids:
        facts.append(nf)

with open('content/catalog/facts.json', 'w', encoding='utf-8') as fp:
    json.dump(facts, fp, indent=2, ensure_ascii=False)
print("Updated content/catalog/facts.json with new facts!")

