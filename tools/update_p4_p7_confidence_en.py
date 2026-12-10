import re

def update_sources_confidence_en():
    path = 'content/pages/en/sources-confidence.md'
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    new_section = """<!-- Classification Table (P7 Four-Tier Design) -->
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. Four-Tier Engineering Confidence Framework
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 16px;">
      User-facing badges combine color, icon, and text (color + icon + text) with accessible contrast ratios (&ge; 4.5:1). Internal A&ndash;E grades are maintained for auditing and hidden from public views. Red is strictly reserved for human life-safety, fire egress, and structural compliance warnings.
    </p>

    <div style="overflow-x: auto;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
        <thead>
          <tr style="background: #0f172a; color: #ffffff;">
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 140px;">Confidence Level</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">Definition &amp; Foundation</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">How Engineers Use It</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">How Not to Use It</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">Example</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534; background: #f0fdf4;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #16a34a; margin-right: 6px;"></span>🟢 Official Source
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Published national/industry standards, OEM specifications, certified laboratory test reports</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #166534;">Direct design input; verify part number revisions and regional amendments.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not ignore manufacturer manufacturing tolerances.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 cylinder profile, EN 1303 torque limits</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e; background: #fefce8;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #ca8a04; margin-right: 6px;"></span>🟡 Secondary Ref
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Third-party teardowns, comparative benchmark tests, industry media measurements</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #854d0e;">Cross-validate against at least two independent sources for feasibility studies.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not use as sole justification for production tooling.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Tedee 2022 tested torque, retail gearbox parameters</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #1e40af; background: #eff6ff;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #2563eb; margin-right: 6px;"></span>🔵 Engineering Hypo
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Theoretical physics models, powertrain efficiency estimates, engineering assumptions</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #1e40af;">Serves as starting point; must be experimentally calibrated on physical test benches.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not treat as verified ground truth in mass-production firmware.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Powertrain efficiency &eta;=35%, 4D state truth table</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #475569; background: #f8fafc;">
              <span style="display: inline-block; width: 8px; height: 8px; border: 1.5px dashed #64748b; margin-right: 6px;"></span>⚪ Unacquired (Field Check)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Lacks unified public standards or field variations prevent cataloging</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #475569;">Cannot be assumed; requires physical measurement with precision calipers on-site.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Never guess or estimate numbers without field measurement.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Strike pocket cavity depth, weathered door sagging torque</td>
          </tr>
          <tr style="border-top: 2px solid #ef4444;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #b91c1c; background: #fef2f2;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #dc2626; margin-right: 6px;"></span>🔴 Safety Critical
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">EN 179 / EN 1125 panic egress, EN 1634 fire/smoke integrity standards</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #b91c1c;">Requires individual audit; retrofit motors must never obstruct instant manual escape.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Never install non-approved actuators on emergency or fire barrier doors.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Panic exit push-bars, certified fire escape doors</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>"""

    start_sec = c.find('<section id="tier-definitions"')
    end_sec = c.find('</section>', start_sec) + 10
    if start_sec != -1:
        c = c[:start_sec] + new_section + c[end_sec:]

    with open(path, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("Updated en sources-confidence.md")

update_sources_confidence_en()
