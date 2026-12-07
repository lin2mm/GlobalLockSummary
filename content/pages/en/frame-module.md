---
title: "Frame Sensing Module Power & Near-Field Wireless Handshake Analysis"
description: "Engineering analysis of frame-mounted independent sensing modules for retrofit smart locks: battery power budget methodology templates, BLE vs Thread near-field wireless comparisons, degradation policies, and anti-replay security rules (Tier D engineering hypotheses)."
slug: "frame-module.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">FRAME-COMMUNICATIONS &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Hypothesis &middot; Confidence D (Engineering Hypothesis)
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Frame Sensing Module Power &amp; Near-Field Wireless Analysis</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Placing bolt engagement and door position sensors on the door frame requires resolving independent battery life and low-power wireless synchronization with the smart lock actuator. All parameters on this page are <b>designated as Confidence D (engineering hypotheses) or Confidence E (unacquired/pending)</b> without empirical lifetime claims.
  </p>
</div>

<h2 id="power-budget">1. Power Budget &amp; Battery Life Estimation Template</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  Frame sensing units must operate from compact primary coin cells (such as CR2032, CR2450, or 1/2 AA LiSOCl2). Rigorous service life estimation must be partitioned across five critical hardware inputs:
</p>

<ul style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 18px;">
  <li><b>Input 1: Usable Cell Capacity (C_eff):</b> Nominal rating derated for pulse loads and low ambient temperatures (typically 60% to 75% derating on coin cells).</li>
  <li><b>Input 2: Deep Sleep Current (I_sleep):</b> Quiescent draw of microcontroller RTC, LDO leakage, and passive pull-ups (typically targeted at 1.5 to 3.5 &mu;A).</li>
  <li><b>Input 3: Daily Event Frequency (N_events):</b> Door opening and deadbolt throws per day (e.g. 20 to 40 events/day).</li>
  <li><b>Input 4: Active Sensing Pulse (I_sense, t_sense):</b> ADC sampling duration for 4-state resistor decoding (e.g. 100 &mu;s at 1.2 mA peak).</li>
  <li><b>Input 5: RF Transmission Burst (I_tx, t_tx):</b> Packet transmission and acknowledgment window (e.g. 8 ms at 15 mA peak).</li>
</ul>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">Power Consumption Model Formula (Illustrative Template)</h3>
  <p style="font-size: 0.88rem; color: #334155; line-height: 1.6;">
    Daily Charge Consumption Model:<br/>
    <code>Q_day = (I_sleep &times; 24h) + N_events &times; (I_sense &times; t_sense + I_tx &times; t_tx)</code><br/>
    Theoretical Operating Lifetime:<br/>
    <code>Life_days = C_eff / Q_day</code>
  </p>
  <div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 10px 14px; font-size: 0.82rem; color: #78350f;">
    <b>Engineering Disclaimer:</b> Numerical variables above represent an illustrative calculation template. Battery self-discharge and RF retries severely affect field results. Concrete battery longevity is designated as <b>pending physical bench verification (Tier D)</b>.
  </div>
</div>

<h2 id="wireless-handshake">2. Lock-to-Frame Near-Field Wireless Modalities</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  While the lock and frame module are separated by only 5&ndash;20 mm, metal door stiles and weather gaskets create RF shielding. Candidate near-field protocols are evaluated below:
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Candidate Protocol</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Physical Layer &amp; Architecture</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Power &amp; Latency Profile</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Risk</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. Proprietary 2.4GHz Fast Beacon</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Connectionless advertising packets with rolling cryptographic counters</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">3&ndash;5 ms burst; negligible transmitter energy per cycle</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No link-layer acknowledgment; single packet loss drops event</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence D (Engineering Hypothesis)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. BLE Connection Oriented (L2CAP)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Long-interval keepalive channel (e.g. 1s) with low-latency slave latency</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Guaranteed link-layer retransmissions; fast event response</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Periodic connection events deplete small coin cells over time</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence D (Engineering Hypothesis)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. Thread / CoAP Sleepy End Device</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">802.15.4 SED connected directly to home Matter mesh fabric</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Native interoperability across Matter ecosystems</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Large flash/RAM footprint; complex commissioning; higher active current</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence D (Engineering Hypothesis)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. Inductive NFC Coupling</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Actuator emits magnetic field; frame sensor operates passively</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Enables battery-free frame installation via wireless power transfer</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Extremely sensitive to alignment gaps (&gt;15 mm); steel doors degrade coupling</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence E (Unacquired / Pending)</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="degradation-safety">3. Failure Degradation &amp; Security Requirements</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">Graceful Degradation Policies</h3>
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.7;">
    <li><b>Handshake Timeout:</b> When locking is triggered, if frame confirmation is missing after 2.0s, the system must forbid "locked" status and raise an unverified warning.</li>
    <li><b>Inferred State Assertion:</b> When the frame unit is offline, the smart lock can only announce internal motor travel completion, strictly avoiding safety-critical door confirmations.</li>
  </ul>
  <h3 style="font-size: 1.05rem; color: #0f172a; margin-top: 14px;">Cryptographic &amp; Security Rules</h3>
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>Out-of-Band Pairing:</b> The frame module must be provisioned with an asymmetric or pre-shared key tied to the actuator to prevent crosstalk between adjacent apartments.</li>
    <li><b>Anti-Replay Counter:</b> Sensor payloads must include a monotonic counter and AES-128-CCM authentication tag to thwart replay attacks.</li>
    <li><b>Secure OTA Verification:</b> If the frame module supports over-the-air firmware updates, ECDSA digital signatures are required per CRA Class I standards.</li>
  </ol>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline;">Branch 4: Powertrain &amp; Gear Ratios</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Master Index</a> &middot; <a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline;">Data Confidence Framework</a>
</div>
