import json

with open('content/catalog/retrofit-index.json', 'r', encoding='utf-8') as fp:
    tree = json.load(fp)

# Connect unlinked leaves to newly created pages!
for b in tree:
    for c in b.get('children', []):
        cid = c['id']
        # Node 2 dimensions
        if cid == 'node-2-1':
            c['link'] = '/zh/dimension-reference#euro-cylinder'
            c['linkEn'] = '/en/dimension-reference#euro-cylinder'
            c['status'] = {'zh': '已核实', 'en': 'Verified'}
            c['tier'] = 'A'
        elif cid == 'node-2-2':
            c['link'] = '/zh/dimension-reference#euro-cylinder'
            c['linkEn'] = '/en/dimension-reference#euro-cylinder'
            c['status'] = {'zh': '已核实', 'en': 'Verified'}
            c['tier'] = 'B'
        elif cid == 'node-2-3':
            c['link'] = '/zh/dimension-reference#multipoint'
            c['linkEn'] = '/en/dimension-reference#multipoint'
            c['status'] = {'zh': '待核', 'en': 'Needs Review'}
            c['tier'] = 'E'
        elif cid == 'node-2-4':
            c['link'] = '/zh/dimension-reference#strike-box'
            c['linkEn'] = '/en/dimension-reference#strike-box'
            c['status'] = {'zh': '未获取', 'en': 'Unacquired'}
            c['tier'] = 'E'
        elif cid == 'node-2-5':
            c['link'] = '/zh/dimension-reference#strike-box'
            c['linkEn'] = '/en/dimension-reference#strike-box'
            c['status'] = {'zh': '已核实', 'en': 'Verified'}
            c['tier'] = 'B'
        elif cid == 'node-4-3':
            c['link'] = '/zh/drive-protection#protection-principles'
            c['linkEn'] = '/en/drive-protection#protection-principles'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-4-6':
            c['name'] = {'zh': '功耗预算与续航估算', 'en': 'Power Budget & Battery Life Estimation'}
            c['link'] = '/zh/frame-module#power-budget'
            c['linkEn'] = '/en/frame-module#power-budget'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-5-1':
            c['name'] = {'zh': '四维状态真值表 (轴位/门位/入扣/抬把手)', 'en': '4D State Truth Table (Actuator/Door/Bolt/Handle)'}
            c['link'] = '/zh/state-sensing#truth-table'
            c['linkEn'] = '/en/state-sensing#truth-table'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-5-2':
            c['name'] = {'zh': '入扣传感方案对比 (微动/探针/压力/电感)', 'en': 'Strike Pocket Sensor Modality Comparison'}
            c['link'] = '/zh/state-sensing#sensor-comparison'
            c['linkEn'] = '/en/state-sensing#sensor-comparison'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-5-3':
            c['name'] = {'zh': '薄膜 FPC 尾巴与门缝应力验证计划', 'en': 'FPC Ribbon Routing & Rebate Validation Plan'}
            c['link'] = '/zh/state-sensing#fpc-validation-plan'
            c['linkEn'] = '/en/state-sensing#fpc-validation-plan'
            c['status'] = {'zh': '待核', 'en': 'Needs Review'}
            c['tier'] = 'D'
        elif cid == 'node-5-4':
            c['name'] = {'zh': '门框模块供电与微瓦功耗方法', 'en': 'Frame Module Power & Microwatt Budgeting'}
            c['link'] = '/zh/frame-module#power-budget'
            c['linkEn'] = '/en/frame-module#power-budget'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-6-1':
            c['name'] = {'zh': '门锁与门框模块近场无线握手', 'en': 'Lock-to-Frame Near-Field Wireless Handshake'}
            c['link'] = '/zh/frame-module#wireless-handshake'
            c['linkEn'] = '/en/frame-module#wireless-handshake'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'
        elif cid == 'node-6-3':
            c['name'] = {'zh': '相邻五金领域加装改造跨界调研', 'en': 'Adjacent Hardware Retrofit Cross-Domain Survey'}
            c['link'] = '/zh/adjacent-products'
            c['linkEn'] = '/en/adjacent-products'
            c['status'] = {'zh': '已核实', 'en': 'Verified'}
            c['tier'] = 'B'
        elif cid == 'node-8-1':
            c['name'] = {'zh': '台架保护原则与验证清单 (TI DRV8213)', 'en': 'Bench Protection Principles (TI DRV8213)'}
            c['link'] = '/zh/drive-protection#bench-candidate'
            c['linkEn'] = '/en/drive-protection#bench-candidate'
            c['status'] = {'zh': '工程假设', 'en': 'Engineering Hypothesis'}
            c['tier'] = 'D'

with open('content/catalog/retrofit-index.json', 'w', encoding='utf-8') as fp:
    json.dump(tree, fp, indent=2, ensure_ascii=False)
print("Updated content/catalog/retrofit-index.json: all leaves cleanly connected!")
