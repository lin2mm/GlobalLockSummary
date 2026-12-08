import re

zh_replacement = """
<section class="task-portal-section" aria-label="你来 GlobalLockSummary 想完成什么任务？" style="margin: 24px 0 32px; padding: 24px; background: #ffffff; border: 1.5px solid var(--color-border, #cbd5e1); border-radius: 12px; box-shadow: 0 4px 12px rgba(11,29,71,0.04);">
  <h2 style="font-size: 1.45rem; font-weight: 800; color: var(--color-primary-dark, #0B1D47); margin-top: 0; margin-bottom: 0.5rem; letter-spacing: -0.01em;">你来 GlobalLockSummary 想完成什么任务？</h2>
  <p style="font-size: 0.92rem; color: var(--color-text-muted, #475569); margin-bottom: 1.5rem; line-height: 1.5;">三大专业路径并列互通，直达现场工程实态与核心数据：</p>
  
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px;">
    <!-- 01 Installer -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">01 · 门锁识别与安装人员 (Installer / Locksmith / Field Technician)</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">识别门锁并检查兼容性</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>执行路径：</strong><a href="/zh/identify" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">识别</a> → <a href="/zh/locks" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">锁型库</a> → <a href="/zh/measure" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">测量</a> → <a href="/zh/engineering-matrices" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">兼容性判断</a>
        </div>
      </div>
      <a href="/zh/identify" style="display: inline-block; text-align: center; background: var(--color-primary, #1d4ed8); color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">识别门锁并检查兼容性 →</a>
    </div>

    <!-- 02 Mechanical Engineer -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">02 · 智能锁产品与机械工程师 (Product Manager / Mechanical Engineer / R&D)</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">研究与设计</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>执行路径：</strong><a href="/zh/competitors" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">竞品</a> → <a href="/zh/design-guide" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">机械架构</a> → <a href="/zh/torque-current-estimate" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">扭矩与电机</a> → <a href="/zh/adapters" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">转接</a> → <a href="/zh/field-issues" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">测试</a>
        </div>
      </div>
      <a href="/zh/design-guide" style="display: inline-block; text-align: center; background: var(--color-primary-dark, #0B1D47); color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">研究与设计 →</a>
    </div>

    <!-- 03 Researcher -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">03 · 技术研究与产品决策人员 (Researcher / Product Strategist / Sourcing)</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">探索与对比</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>执行路径：</strong><a href="/zh/locks" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">锁型库</a> → <a href="/zh/competitors" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">竞品对比</a> → <a href="/zh/competitors-timeline" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">技术演进</a> → <a href="/zh/standards" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">标准</a> → <a href="/zh/data" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">数据中心</a>
        </div>
      </div>
      <a href="/zh/data" style="display: inline-block; text-align: center; background: #334155; color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">探索与对比 →</a>
    </div>
  </div>

  <div style="margin-top: 18px; padding-top: 14px; border-top: 1px solid var(--color-border-subtle, #e2e8f0); font-size: 0.85rem; color: var(--color-text-muted, #475569); text-align: center;">
    不确定从哪里开始？<a href="/zh/search" style="color: var(--color-primary, #1d4ed8); font-weight: 700; text-decoration: underline;">搜索品牌、锁具型号、尺寸或技术问题 →</a>
  </div>
</section>
"""

en_replacement = """
<section class="task-portal-section" aria-label="What do you want to accomplish at GlobalLockSummary?" style="margin: 24px 0 32px; padding: 24px; background: #ffffff; border: 1.5px solid var(--color-border, #cbd5e1); border-radius: 12px; box-shadow: 0 4px 12px rgba(11,29,71,0.04);">
  <h2 style="font-size: 1.45rem; font-weight: 800; color: var(--color-primary-dark, #0B1D47); margin-top: 0; margin-bottom: 0.5rem; letter-spacing: -0.01em;">What do you want to accomplish at GlobalLockSummary?</h2>
  <p style="font-size: 0.92rem; color: var(--color-text-muted, #475569); margin-bottom: 1.5rem; line-height: 1.5;">Three parallel professional workflows with direct access to hardware data and specs:</p>
  
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px;">
    <!-- 01 Installer -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">01 · Installer / Locksmith / Field Technician</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">Identify lock and verify compatibility</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>Path:</strong> <a href="/en/identify" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Identify</a> → <a href="/en/locks" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Catalog</a> → <a href="/en/measure" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Measure</a> → <a href="/en/engineering-matrices" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Compatibility</a>
        </div>
      </div>
      <a href="/en/identify" style="display: inline-block; text-align: center; background: var(--color-primary, #1d4ed8); color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">Identify Lock & Check Compatibility →</a>
    </div>

    <!-- 02 Mechanical Engineer -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">02 · Product Manager / Mechanical Engineer / R&D</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">Research and design</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>Path:</strong> <a href="/en/competitors" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Competitors</a> → <a href="/en/design-guide" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Architecture</a> → <a href="/en/torque-current-estimate" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Torque & Motor</a> → <a href="/en/adapters" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Adapters</a> → <a href="/en/field-issues" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Testing</a>
        </div>
      </div>
      <a href="/en/design-guide" style="display: inline-block; text-align: center; background: var(--color-primary-dark, #0B1D47); color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">Research & Design →</a>
    </div>

    <!-- 03 Researcher -->
    <div style="background: var(--color-bg-subtle, #f8fafc); border: 1px solid var(--color-border-subtle, #e2e8f0); border-radius: 8px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <div style="font-size: 0.75rem; font-weight: 700; color: var(--color-primary, #1d4ed8); text-transform: uppercase; margin-bottom: 6px;">03 · Researcher / Product Strategist / Sourcing</div>
        <h3 style="font-size: 1.05rem; color: var(--color-text, #0f172a); margin: 0 0 8px; font-weight: 700; line-height: 1.4;">Explore and compare</h3>
        <div style="font-size: 0.82rem; color: var(--color-text-muted, #475569); margin-bottom: 14px; line-height: 1.6;">
          <strong>Path:</strong> <a href="/en/locks" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Catalog</a> → <a href="/en/competitors" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Competitors</a> → <a href="/en/competitors-timeline" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Timeline</a> → <a href="/en/standards" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Standards</a> → <a href="/en/data" style="color: var(--color-primary, #1d4ed8); text-decoration: underline;">Data Hub</a>
        </div>
      </div>
      <a href="/en/data" style="display: inline-block; text-align: center; background: #334155; color: #ffffff; padding: 10px 14px; border-radius: 6px; font-weight: 700; text-decoration: none; font-size: 0.88rem;">Explore & Compare →</a>
    </div>
  </div>

  <div style="margin-top: 18px; padding-top: 14px; border-top: 1px solid var(--color-border-subtle, #e2e8f0); font-size: 0.85rem; color: var(--color-text-muted, #475569); text-align: center;">
    Unsure where to begin? <a href="/en/search" style="color: var(--color-primary, #1d4ed8); font-weight: 700; text-decoration: underline;">Search brands, lock models, dimensions, or technical queries →</a>
  </div>
</section>
"""

# 1. Update Chinese index.md
with open("content/pages/zh/index.md", "r", encoding="utf-8") as f:
    zh_content = f.read()

# Replace Task A/B/C banner
zh_content = re.sub(r'<div class="task-entry-banner"[\s\S]*?</div>\s*</div>', zh_replacement.strip(), zh_content, count=1)
# Also replace any remaining old blue #0284c7 with design token
zh_content = zh_content.replace("#0284c7", "var(--color-primary, #1d4ed8)")

with open("content/pages/zh/index.md", "w", encoding="utf-8") as f:
    f.write(zh_content)

# 2. Update English index.md
with open("content/pages/en/index.md", "r", encoding="utf-8") as f:
    en_content = f.read()

en_content = re.sub(r'<div class="task-entry-banner"[\s\S]*?</div>\s*</div>', en_replacement.strip(), en_content, count=1)
en_content = en_content.replace("#0284c7", "var(--color-primary, #1d4ed8)")

with open("content/pages/en/index.md", "w", encoding="utf-8") as f:
    f.write(en_content)

print("Updated Task portal in zh and en index.md with exact requirements and design tokens.")
