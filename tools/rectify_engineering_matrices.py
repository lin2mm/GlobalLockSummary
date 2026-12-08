import json

with open("content/catalog/engineering-matrices.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Rectify M1
for item in data.get("M1_compatibility", []):
    item["provenance"] = "工程估算 / 行业通用几何推断"
    # US-27 compatibility_status
    if item.get("lock_model_id") == "US-27":
        item["compatibility_status"] = "Unknown (待实机门态挂载测试)"
        item["evidence"] = "无现存台架物理实测记录; ANSI A156.36 编号仅为机械规范"
    else:
        if item.get("compatibility_status") == "Verified Compatible":
            item["compatibility_status"] = "Unknown (待实测)"
            item["evidence"] = "规格尺寸相符, 缺少挂载物理测试记录"

# Rectify M2
for item in data.get("M2_torque_motor", []):
    item["provenance"] = "工程估算 / 理论力学建模"
    # motor_id and voltage explanation
    if "12V" in item.get("motor_id", "") and item.get("operating_voltage_V") == 6.0:
        item["motor_id"] = "MOT-DC-GEARED-6V"
        item["motor_note"] = "纠正型号: 采用 4 节 AA 电池 6.0V 额定供电微型减速电机"
    
    # rpm, gear_ratio, current, efficiency
    item["rpm"] = "工程假设 (以 3秒完成 90° 行程反推约 15~20 RPM)"
    item["gear_ratio"] = "工程假设 (行星齿轮箱典型比值 1:80~1:120)"
    item["operating_current"] = "工程假设 (基于 6V 减速电机空载~额定阻抗估算约 200~350 mA)"
    item["peak_current"] = "工程假设 (堵转工况极限估算约 1.2~1.8 A)"
    item["efficiency"] = "工程假设 (金属/塑胶混合减速齿轮系效率估算约 65%~75%)"
    item["estimated_battery_life"] = "工程假设 (日均 10 次开闭, 4×AA 估算约 180~240 天)"
    item["verification_status"] = "工程假设 (缺乏台架物理动态传感器数据)"

# Rectify M3
for item in data.get("M3_adapter_manufacturing", []):
    item["provenance"] = "工程估算 / 试制验证"
    item["prototype_status"] = "待实装测试 (缺乏对应物理 test_record 文件)"
    item["CAD_reference"] = "未获取 (本站仅提供几何公差规范, 3D 原型文件待上传)"

with open("content/catalog/engineering-matrices.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Rectified matrices: M1={len(data['M1_compatibility'])}, M2={len(data['M2_torque_motor'])}, M3={len(data['M3_adapter_manufacturing'])}")
