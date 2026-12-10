import json

with open('content/catalog/timeline.json', 'r', encoding='utf-8') as f:
    brands = json.load(f)

for b in brands:
    for g in b['generations']:
        # Ensure dimensionsMm is dict
        if isinstance(g.get('dimensionsMm'), str):
            val = g['dimensionsMm']
            val_en = val.replace('(含原装旋钮总成)', '(including original knob assembly)') \
                        .replace('(主体圆柱体净尺寸，不含外饰圈)', '(net cylinder body, excluding trim ring)')
            g['dimensionsMm'] = {'zh': val, 'en': val_en}
        
        # Ensure torque is dict or clean string
        if isinstance(g.get('torque'), str) and any(ord(c) > 127 for c in g['torque']):
            t = g['torque']
            t_en = t.replace('(峰值堵转 2.2 N·m)', '(peak stall 2.2 N·m)')
            g['torque'] = {'zh': t, 'en': t_en}
            
        # Ensure power is dict
        if isinstance(g.get('power'), str):
            p = g['power']
            p_en = p.replace('4x AA 电池', '4x AA batteries') \
                    .replace('内置 Power Pack 可充电锂电池包 (USB-C)', 'Built-in rechargeable Li-ion Power Pack (USB-C)') \
                    .replace('Power Pack 可充电锂电池包 (USB-C)', 'Power Pack rechargeable Li-ion battery pack (USB-C)') \
                    .replace('内置一体化锂离子可充电电池 (磁吸接口)', 'Built-in rechargeable Li-ion battery (magnetic dock)') \
                    .replace('内置 3000mAh 聚合物锂电池 (Micro-USB/磁吸充电)', 'Built-in 3000mAh Li-Po battery (Micro-USB/magnetic dock)') \
                    .replace('3 节 CR123A 3V 锂原电池', '3x CR123A 3V primary lithium batteries') \
                    .replace('4 节 AA 碱性电池', '4x AA alkaline batteries') \
                    .replace('可插拔专属充电锂电池包 (USB-C)', 'Detachable dedicated rechargeable Li-ion pack (USB-C)') \
                    .replace('4 节 CR123A 3V 锂电池', '4x CR123A 3V lithium batteries')
            g['power'] = {'zh': p, 'en': p_en}
            
        # Ensure connectivity is dict
        if isinstance(g.get('connectivity'), str):
            conn = g['connectivity']
            conn_en = conn.replace('(内部测试)', '(field test)') \
                          .replace('Apple HomeKit 原生芯片', 'Apple HomeKit native chip') \
                          .replace('(无需网桥)', '(no bridge required)') \
                          .replace('(需 Yale Connect Wi-Fi 网桥)', '(requires Yale Connect Wi-Fi bridge)') \
                          .replace('(分型号)', '(model specific)') \
                          .replace('(原生)', '(native)') \
                          .replace('内置 Wi-Fi', 'Built-in Wi-Fi')
            g['connectivity'] = {'zh': conn, 'en': conn_en}
            
        # Ensure releaseSource is dict
        if isinstance(g.get('releaseSource'), str):
            rs = g['releaseSource']
            rs_en = rs.replace('[注: 固件 Matter 1.2 认证于 2024 初全面推送]', '[Note: Matter 1.2 firmware rolled out in early 2024]') \
                      .replace('[注: Apple HomeKit 固件于 2021 上半年获得官方认证推送]', '[Note: Apple HomeKit firmware certified in H1 2021]') \
                      .replace('[注: 仅在波兰等欧洲局部市场限量发售]', '[Note: Limited launch in select European markets like Poland]') \
                      .replace('[注: 北美部分渠道仍保留旧款销售]', '[Note: Previous models retained in select North American channels]') \
                      .replace('[注: 丹麦 Poly-Control 官方发售]', '[Note: Official Poly-Control Denmark launch]') \
                      .replace('[注: 正式引入 Zigbee 3.0 与 HomeKit 认证版本]', '[Note: Formally introduced Zigbee 3.0 and HomeKit certified SKUs]')
            g['releaseSource'] = {'zh': rs, 'en': rs_en}

with open('content/catalog/timeline.json', 'w', encoding='utf-8') as f:
    json.dump(brands, f, indent=2, ensure_ascii=False)

print("timeline.json fully bilingualized!")
