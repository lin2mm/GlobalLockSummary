import re

def update_sources_confidence_zh():
    path = 'content/pages/zh/sources-confidence.md'
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    new_section = """<!-- 分级定义表 (P7 四档可信度设计) -->
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. 四档工程数据可信度分级体系
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 16px;">
      前端展示采用四档颜色与文字组合（颜色 + 图标 + 文字），严格满足无障碍对比度要求（≥ 4.5:1）。内部保留 A~E 审计层，页面不展示内部编号。红色仅用于人身安全、紧急逃生与防火风险提示。
    </p>

    <div style="overflow-x: auto;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
        <thead>
          <tr style="background: #0f172a; color: #ffffff;">
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 140px;">可信度等级</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">定义与数据基础</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">工程师怎么用</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">不能怎么用</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">典型示例</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534; background: #f0fdf4;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #16a34a; margin-right: 6px;"></span>🟢 官方资料
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">国家/行业标准正文、一手厂商规格书、官方认证报告</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #166534;">可作为设计输入，但仍要核对具体型号与标准版本号。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能忽略区域修正案或不同厂家的公差累积。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 锁芯截面、EN 1303 扭矩规范</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e; background: #fefce8;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #ca8a04; margin-right: 6px;"></span>🟡 二手参考
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">第三方技术文章、机构横向评测、行业媒体实测报道</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #854d0e;">先交叉验证至少两家独立来源，用于方案预研。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能直接作为开模或受力安全边界的唯一依据。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Tedee 2022 横评实测扭矩、零售齿轮箱参数</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #1e40af; background: #eff6ff;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #2563eb; margin-right: 6px;"></span>🔵 工程假设
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">理论物理推导公式、电机传动效率模型、工程经验假设</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #1e40af;">只作研发起点，必须在实验台架或现场环境中实测标定。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能当作既成事实，严禁直接用于量产固件参数固化。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">动力总成效率 η=35%、四维状态真值表</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #475569; background: #f8fafc;">
              <span style="display: inline-block; width: 8px; height: 8px; border: 1.5px dashed #64748b; margin-right: 6px;"></span>⚪ 未获取 (需实测)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">缺乏公开统一标准，或行业各厂尺寸发散无法查表</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #475569;">不得直接使用，必须到现场拿工规量具采样测量。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">绝对严禁凭主观臆想填补数值，不得推测估算。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">扣盒口袋避空深度、受潮老木门下沉卡阻力矩</td>
          </tr>
          <tr style="border-top: 2px solid #ef4444;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #b91c1c; background: #fef2f2;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #dc2626; margin-right: 6px;"></span>🔴 安全风险 (铁律警示)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">EN 179 / EN 1125 紧急逃生、EN 1634 防火密封隔离</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #b91c1c;">需单独评估，任何后装方案不得妨碍单手推压即刻逃生。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">严禁后装加装电机锁死逃生通道或破坏防火门认证。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">逃生推杠门、防火防烟入户防火门</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>"""

    # Replace tier-definitions section
    start_sec = c.find('<section id="tier-definitions"')
    end_sec = c.find('</section>', start_sec) + 10
    if start_sec != -1:
        c = c[:start_sec] + new_section + c[end_sec:]

    # Remove internal tier text like Tier A / Tier B from public visible text
    c = c.replace('A 级 (Tier A)', '官方资料 (一级)')
    c = c.replace('B 级 (Tier B)', '官方资料 (二级)')
    c = c.replace('C 级 (Tier C)', '二手参考')
    c = c.replace('D 级 (Tier D)', '工程假设')
    c = c.replace('E 级 (Tier E)', '未获取 (需实测)')

    with open(path, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("Updated zh sources-confidence.md")

update_sources_confidence_zh()
