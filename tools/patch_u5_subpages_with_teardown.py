for lang in ['zh', 'en']:
    # 1. Nuki Ultra
    p_ultra = f'content/pages/{lang}/competitors-nuki-smart-lock-ultra.md'
    with open(p_ultra, 'r', encoding='utf-8') as f:
        c = f.read()
    
    img_ultra = f'''<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; margin-bottom: 24px; text-align: center;">
  <img src="/assets/img/competitors/nuki-ultra-teardown.svg" alt="Nuki Ultra 尺寸与透视图" style="max-width: 100%; height: auto;"/>
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 6px;">示意，非尺寸依据 &middot; 测量基准：Ø58mm 圆柱体净外径，轴向深度 54mm（不含底盘装饰圈）</div>
</div>

'''
    if 'nuki-ultra-teardown.svg' not in c:
        idx = c.find('<h2 id="key-specs">')
        if idx != -1:
            c = c[:idx] + img_ultra + c[idx:]
            with open(p_ultra, 'w', encoding='utf-8') as f:
                f.write(c)
            print(f"Added teardown SVG to {p_ultra}")

    # 2. Tedee PRO
    p_tedee = f'content/pages/{lang}/competitors-tedee-pro.md'
    with open(p_tedee, 'r', encoding='utf-8') as f:
        c2 = f.read()
    
    img_tedee = f'''<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; margin-bottom: 24px; text-align: center;">
  <img src="/assets/img/competitors/tedee-pro-teardown.svg" alt="Tedee PRO 尺寸与透视图" style="max-width: 100%; height: auto;"/>
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 6px;">示意，非尺寸依据 &middot; 测量基准：Ø45mm 紧凑圆柱体外径，轴向深度 55mm</div>
</div>

'''
    if 'tedee-pro-teardown.svg' not in c2:
        idx2 = c2.find('<h2 id="key-specs">')
        if idx2 != -1:
            c2 = c2[:idx2] + img_tedee + c2[idx2:]
            with open(p_tedee, 'w', encoding='utf-8') as f:
                f.write(c2)
            print(f"Added teardown SVG to {p_tedee}")

