p_ultra = 'content/pages/en/competitors-nuki-smart-lock-ultra.md'
with open(p_ultra, 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('alt="Nuki Ultra 尺寸与透视图"', 'alt="Nuki Ultra Dimensions and Teardown Schematic"')
c = c.replace('示意，非尺寸依据 &middot; 测量基准：Ø58mm 圆柱体净外径，轴向深度 54mm（不含底盘装饰圈）', 'Schematic illustration, not for molding &middot; Measurement: Ø58mm net outer diameter, 54mm axial depth (excluding trim ring)')
with open(p_ultra, 'w', encoding='utf-8') as f:
    f.write(c)

p_tedee = 'content/pages/en/competitors-tedee-pro.md'
with open(p_tedee, 'r', encoding='utf-8') as f:
    c2 = f.read()
c2 = c2.replace('alt="Tedee PRO 尺寸与透视图"', 'alt="Tedee PRO Dimensions and Teardown Schematic"')
c2 = c2.replace('示意，非尺寸依据 &middot; 测量基准：Ø45mm 紧凑圆柱体外径，轴向深度 55mm', 'Schematic illustration, not for molding &middot; Measurement: Ø45mm compact cylinder diameter, 55mm axial depth')
with open(p_tedee, 'w', encoding='utf-8') as f:
    f.write(c2)

print("Fixed English teardown SVG caption CJK!")
