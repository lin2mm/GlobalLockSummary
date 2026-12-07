# -*- coding: utf-8 -*-
import os
import yaml

content_families_dir = 'content/families'
findings = []

for f in os.listdir(content_families_dir):
    if f.endswith('.yaml') or f.endswith('.yml'):
        p = os.path.join(content_families_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            data = yaml.safe_load(fp)
            
        m = data.get('measurements', {})
        for m_key, m_val in m.items():
            if isinstance(m_val, dict):
                # 如果有 zh 但缺失 en
                if 'zh' in m_val and 'en' not in m_val:
                    findings.append((f, m_key, m_val['zh']))

print(f"Total measurements with missing en: {len(findings)}")
for f, k, z in findings[:15]:
    print(f"  {f} -> {k}: {z}")
