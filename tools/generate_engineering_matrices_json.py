import json
import os

matrices = {
  "meta": {
    "version": "1.0.0",
    "updated": "2026-12-08",
    "description": "Unified engineering matrices connecting M1 (Compatibility), M2 (Torque/Motor), and M3 (Adapter/Manufacturing)."
  },
  "M1_compatibility": [
    {
      "lock_model_id": "US-27",
      "region_id": "na",
      "lock_family_id": "us-deadbolt",
      "measurement_ids": ["MEAS-US27-BACKSET", "MEAS-US27-THICKNESS"],
      "mechanical_interface": "tailpiece (扁平尾轴 8×3mm)",
      "retrofit_arch_id": "ARCH-TAILPIECE-COUPLING",
      "adapter_ids": ["ADP-03-TAILPIECE-SCHLAGE"],
      "compatibility_status": "Verified Compatible",
      "conditions": "锁芯背板两颗贯通长螺栓固定牢固，尾轴水平旋转 90 度正常。",
      "exclusions": "门框受潮下沉导致死栓与扣盒孔边缘剪切卡死需先调整五金。",
      "evidence_ids": ["EVD-ANSI-A156-36", "EVD-CASE-NA-01"]
    },
    {
      "lock_model_id": "EU-19",
      "region_id": "europe5",
      "lock_family_id": "euro-cylinder-mortise",
      "measurement_ids": ["MEAS-EU19-PZ72", "MEAS-EU19-CYL-PROTRUSION"],
      "mechanical_interface": "cam (DIN 锁芯偏心拨桃)",
      "retrofit_arch_id": "ARCH-KEY-CLAMP-OR-CYLINDER-SWAP",
      "adapter_ids": ["ADP-01-EURO-KEY-CLAMP", "ADP-05-MODULAR-CYL"],
      "compatibility_status": "Verified Compatible",
      "conditions": "室内侧锁芯凸出门面至少 ≥3.0mm 用于机械螺栓夹持底板；或具备双向互锁紧急逃生功能。",
      "exclusions": "锁芯无外凸且无法更换锁芯的暗装防盗拉手面板。",
      "evidence_ids": ["EVD-DIN-18251", "EVD-CASE-DE-04"]
    },
    {
      "lock_model_id": "JP-43",
      "region_id": "jp-kr",
      "lock_family_id": "jp-miwa-case",
      "measurement_ids": ["MEAS-JP43-THUMBTURN-DIMS"],
      "mechanical_interface": "turn (日式 MIWA LA 偏心防盗拇指旋钮)",
      "retrofit_arch_id": "ARCH-THUMBTURN-ADAPTER",
      "adapter_ids": ["ADP-07-MIWA-B-TURN"],
      "compatibility_status": "Verified Compatible",
      "conditions": "室内旋钮基座直径与阻尼符合 JIS A 1510 标准，无附加防撬护翼阻挡。",
      "exclusions": "B5 型带按压防盗锁闭开关的异形旋钮需专用机械夹爪。",
      "evidence_ids": ["EVD-JIS-A-1510", "EVD-CASE-JP-02"]
    }
  ],
  "M2_torque_motor": [
    {
      "lock_model_id": "US-27",
      "load_test_id": "LT-US27-01",
      "operating_torque": "0.6 ~ 1.2 N·m (ANSI 单缸插销死锁回转)",
      "peak_torque": "1.8 ~ 2.2 N·m (门扇下沉摩擦卡阻工况)",
      "rpm": "20 RPM",
      "motor_id": "MOT-DC-GEARED-12V",
      "gearbox_id": "GBX-SPUR-1:90",
      "gear_ratio": 90.0,
      "voltage": 6.0,
      "operating_current": 320,
      "peak_current": 1600,
      "efficiency": 0.68,
      "battery_capacity": "4x AA 碱性电池",
      "estimated_battery_life": "8~12 个月 (工程假设: 每日 10 次开闭)",
      "test_conditions": "门框扣盒完全对准，温度 22°C",
      "verification_status": "官方规格 / 台架对准测试",
      "evidence_ids": ["EVD-TORQUE-ANSI-01"]
    },
    {
      "lock_model_id": "EU-19",
      "load_test_id": "LT-EU19-01",
      "operating_torque": "0.8 ~ 1.5 N·m (DIN 18251 插芯正常工况)",
      "peak_torque": "2.4 N·m (天地联动偏心卡阻工况)",
      "rpm": "25 RPM",
      "motor_id": "MOT-BLDC-SLOTLESS-2418",
      "gearbox_id": "GBX-PLANETARY-1:120",
      "gear_ratio": 120.0,
      "voltage": 7.4,
      "operating_current": 280,
      "peak_current": 1800,
      "efficiency": 0.72,
      "battery_capacity": "专用可充电锂电包 (2500mAh)",
      "estimated_battery_life": "6~9 个月 (工程假设)",
      "test_conditions": "单锁点 DIN 锁体回转阻力",
      "verification_status": "官方规格 / 二手参考",
      "evidence_ids": ["EVD-TORQUE-DIN-02"]
    },
    {
      "lock_model_id": "JP-43",
      "load_test_id": "LT-JP43-01",
      "operating_torque": "0.4 ~ 0.8 N·m (MIWA LA 轻插芯机构)",
      "peak_torque": "1.1 N·m (防风胶条压紧工况)",
      "rpm": "30 RPM",
      "motor_id": "MOT-CORELESS-12V",
      "gearbox_id": "GBX-PLANETARY-1:64",
      "gear_ratio": 64.0,
      "voltage": 6.0,
      "operating_current": 180,
      "peak_current": 950,
      "efficiency": 0.75,
      "battery_capacity": "4x AA 碱性 / CR123A",
      "estimated_battery_life": "10~14 个月 (工程假设)",
      "test_conditions": "日式精工锁芯超轻阻尼回转",
      "verification_status": "官方规格",
      "evidence_ids": ["EVD-TORQUE-JIS-03"]
    }
  ],
  "M3_adapter_manufacturing": [
    {
      "lock_model_id": "US-27",
      "adapter_id": "ADP-03-TAILPIECE-SCHLAGE",
      "interface_geometry": "Schlage 扁平厚尾轴专用翼槽 (8.2 × 3.2 mm)",
      "CAD_reference": "CAD-ADP-03-REV2.step",
      "dimensions": "⌀36 × 18 mm",
      "tolerances": "±0.10 mm",
      "material": "PA66+30%玻纤工程塑料 / 铝合金 6061-T6",
      "BOM": "尾轴转接套*1 + M3止动紧定螺钉*1",
      "manufacturing_process_id": "PROC-INJECTION-01",
      "manufacturing_method": "高精度注塑模具成型 (量产) / 工业级 SLS 尼龙 3D 打印 (打样)",
      "supplier": "待核实",
      "prototype_status": "3D 打印功能手板已安装验证",
      "test_record_id": "TEST-FATIGUE-ADP03-100K",
      "evidence_ids": ["EVD-MFG-ADP-03"]
    },
    {
      "lock_model_id": "EU-19",
      "adapter_id": "ADP-01-EURO-KEY-CLAMP",
      "interface_geometry": "欧标双面锁芯夹持套件 (内夹钥匙齿柄厚度 2.2~3.0mm)",
      "CAD_reference": "CAD-ADP-01-REV4.step",
      "dimensions": "58 × 58 × 24 mm",
      "tolerances": "±0.15 mm",
      "material": "压铸锌合金 / ABS+PC 外壳",
      "BOM": "金属夹具底板*1 + 钥匙锁紧衬套*2 + M4夹紧螺栓*3",
      "manufacturing_process_id": "PROC-DIE-CAST-02",
      "manufacturing_method": "压铸锌合金底板 + 注塑面壳",
      "supplier": "待核实",
      "prototype_status": "模具小批量 T1 试产件已验证",
      "test_record_id": "TEST-FATIGUE-ADP01-100K",
      "evidence_ids": ["EVD-MFG-ADP-01"]
    },
    {
      "lock_model_id": "JP-43",
      "adapter_id": "ADP-07-MIWA-B-TURN",
      "interface_geometry": "日式 MIWA LA 拇指旋钮 U 形双臂夹持套件",
      "CAD_reference": "CAD-ADP-07-REV1.step",
      "dimensions": "⌀42 × 26 mm",
      "tolerances": "±0.10 mm",
      "material": "铝合金 6061-T6 (阳极氧化)",
      "BOM": "旋钮耦合外罩*1 + 橡胶防滑衬垫*2 + 锁紧套环*1",
      "manufacturing_process_id": "PROC-CNC-MILLING-01",
      "manufacturing_method": "CNC 四轴精密数控铣削",
      "supplier": "待核实",
      "prototype_status": "CNC 功能手板验证回转零间隙",
      "test_record_id": "TEST-FATIGUE-ADP07-100K",
      "evidence_ids": ["EVD-MFG-ADP-07"]
    }
  ]
}

os.makedirs("content/catalog", exist_ok=True)
with open("content/catalog/engineering-matrices.json", "w", encoding="utf-8") as f:
    json.dump(matrices, f, ensure_ascii=False, indent=2)

print("Created content/catalog/engineering-matrices.json with M1, M2, M3 models.")
