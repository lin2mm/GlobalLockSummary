---
title: "Lock State Sensing & Strike Bolt Detection Engineering Analysis"
description: "A reference to how smart locks and door-state accessories from August, Tedee, SwitchBot and Nuki publicly document door state, lock state, calibration and fault indications, with undisclosed technical details marked as such."
slug: "state-sensing.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">SENSING-ENGINEERING &middot; CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">Step 4 of 7 (R&D Pipeline)</span>
  <a href="/en/site-map" style="color: #cbd5e1; text-decoration: underline;">View Full Pipeline &rarr;</a>
</div>

# Global Smart Lock State Sensing & Detection Reference
## Smart Locks and Door-State Accessories

This page reviews how smart locks and their door-state accessories publicly describe the detection and reporting of **door state, lock state, calibration state, and abnormal conditions**. Door-open/closed state and lock-locked/unlocked state are related, but they are not interchangeable.

> **Evidence boundary:** This page states only product functions, installation relationships, calibration procedures, and fault indications explicitly described in official documentation. Where a manufacturer does not disclose an internal sensor, circuit, algorithm, or decision threshold, it is treated as not publicly disclosed. Internal hardware is not inferred from observed behavior.

## 01 | Brand and Product Examples

### August Smart Lock + DoorSense

August’s DoorSense documentation covers door-state detection, calibration, and reading validation. The troubleshooting section for Connected by August / Yale Access refers to the use of magnetic fields to help determine door state and notes that changes in the magnetic field may affect readings.

DoorSense can be calibrated together with the Smart Lock in the app. August recommends opening and closing the door to validate the door state. If readings are inaccurate, the user can repeat Door State Calibration. August also recommends moving the DoorSense housing closer to the lock and recalibrating.

The Connected by August / Yale Access troubleshooting section also warns that changes to the magnetic field around the lock may affect DoorSense readings. Its examples include removing and replacing the lock’s front faceplate or bringing another magnet near the lock.

- **Confirmed:** The official documentation describes joint calibration of DoorSense and the lock, open/close validation, and recalibration when readings are inaccurate. The Connected by August / Yale Access troubleshooting section discusses the relationship between magnetic fields and readings.
- **Not established:** That the same internal detection method applies to every DoorSense model or software version; the internal sensor model, specific algorithm, or whether the bolt is fully extended.
- **Official source:** [How to Install: DoorSense™](https://support.august.com/what-is-doorsensetm-Hk4vL1A_z)

### Tedee Door Sensor (compatible with PRO, GO, and GO2) + GO / PRO Lock Calibration

The Tedee Door Sensor is a separate door-state sensing accessory. Its official installation guide shows the sensor and magnet mounted on opposing parts of the door assembly, with app calibration for the closed-door position and a slightly open position. The user is then instructed to open and close the door and verify that the door-state image in the app changes accordingly. Tedee’s public description involves measuring the distance between the sensor and magnet; the internal detection method is not publicly disclosed.

Lock calibration on Tedee GO / PRO is a separate process. Tedee describes it as teaching the lock the rotation range required to lock and unlock the door. The documented steps include locking, unlocking, and, when the relevant feature is enabled, pull-spring calibration. Lock calibration and Door Sensor calibration therefore have different purposes.

- **Confirmed:** The Door Sensor is compatible with PRO, GO, and GO2; it separately detects door state; GO / PRO have a lock rotation-range calibration procedure; the two calibration processes have different objectives.
- **Not established:** The specific angle sensor or encoder inside the lock, or the Door Sensor’s detailed internal detection algorithm.
- **Official sources:** [Tedee Door Sensor](https://tedee.com/knowledge-base/tedee-door-sensor/) · [Tedee GO/PRO: calibration](https://tedee.com/knowledge-base/tedee-go-pro-calibration/)

### SwitchBot Lock / Lock Pro

SwitchBot documentation must be applied by model.

**SwitchBot Lock:**
- SwitchBot states that Lock can detect whether the door is open or closed using a magnet.
- The official installation guidance specifies a horizontal distance of no more than 30 mm and a vertical distance of no more than 95 mm between the magnet and the lock body. The vertical distance is measured with the height-adjustable mounting base fully extended.
- SwitchBot Lock’s door-state page states that the magnet should be placed with the white-marked face, or its reverse side, facing the lock’s installation area. The magnetic sensing area is located in the battery installation area.
- The calibration guide says that the Lock must be calibrated during first installation to record its locked and unlocked positions; it can also be recalibrated in settings.
- Battery-replacement recalibration, resistance or jamming associated with misalignment, and reduced turning force due to low battery are documented for SwitchBot Lock. These model-specific statements must not automatically be applied to Lock Pro.
- SwitchBot also provides troubleshooting instructions for cases where the Lock’s app status does not match the actual lock state. The stated requirements include app version 8.4 or later and firmware version 6.8 or later. The instructions include updating the app and firmware and recalibrating. If the status becomes inconsistent after operating the lock with a key, the instructions specify recalibrating with the key. This guidance applies only to SwitchBot Lock.

**SwitchBot Lock Pro:**
- SwitchBot states that the Lock Pro’s magnetic sensing area is at the lower-left side of the dial knob. The magnet can be placed on either side of the dial-knob assembly, at a horizontal distance of 20–40 mm. The magnet-installation page does not mention magnet orientation.
- Lock Pro requires manual calibration at first installation to record locked and unlocked positions. Its official procedure also includes an unlocking test with the door held approximately 10 cm ajar and a locking test after closing the door.
- SwitchBot’s app guidance explains how to view the door-state icon.
- The Lock-specific magnet orientation, horizontal/vertical distances, status-mismatch troubleshooting conditions, and particular fault statements are not extended to Lock Pro unless separate Lock Pro documentation explicitly supports them.

- **Confirmed:** Both models have official documentation on magnet installation and door-state functionality; their sensing-area locations and installation distances differ; both have lock-position calibration procedures.
- **Not established:** The exact magnetic sensing component, the internal angular-position detection method, or whether calibration proves that the bolt is fully engaged.
- **Official sources:**
- [SwitchBot Lock: Check the Status of a Door Opening and Closing](https://support.switch-bot.com/hc/en-us/articles/4416708439191-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock)
- [SwitchBot Lock: Calibrate and Recalibrate](https://support.switch-bot.com/hc/en-us/articles/4416608744215-Calibrate-and-Recalibrate-SwitchBot-Lock)
- [SwitchBot Lock Pro: Install the Magnet](https://support.switch-bot.com/hc/en-us/articles/19627524497687-How-to-Install-the-Magnet-of-SwitchBot-Lock-Pro)
- [SwitchBot Lock Pro: Check Door-Opening and -Closing Status](https://support.switch-bot.com/hc/en-us/articles/21148815315863-How-to-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock-Pro)
- [SwitchBot Lock Pro: Calibrate or Recalibrate](https://support.switch-bot.com/hc/en-us/articles/20338729091223-How-to-Calibrate-or-Recalibrate-SwitchBot-Lock-Pro)
- [SwitchBot Lock: App Status Does Not Match the Real-Life Situation](https://support.switch-bot.com/hc/en-us/articles/4417215711511-What-to-Do-If-the-Status-of-SwitchBot-Lock-on-the-App-Does-Not-Match-In-Real-Life-Situation)
- [SwitchBot Lock: Jamming Troubleshooting](https://support.switch-bot.com/hc/en-us/articles/7911260542999-What-to-Do-If-My-SwitchBot-Lock-Gets-Jammed)

### Nuki Smart Lock + Nuki Door Sensor

The Nuki Door Sensor consists of a sensor and a magnet. Nuki’s Door Sensor installation and troubleshooting documentation applies to Smart Lock 3.0 and newer models. The official installation instructions recommend mounting the sensor on the door frame and the magnet on the inside of the door. The specified distance between them is 0.5–3 cm. The edge of the sensor **farthest from the LED** should be aligned with the lower edge of the magnet.

Nuki explicitly states that the Door Sensor measures magnetic field strength in different door states—closed, ajar, and open—to learn and recognize those states. The door should be moved slowly during the calibration steps. Nuki also notes that temperature changes or changes to the sensor/magnet position may require recalibration.

“Motor blocked” is an abnormal indication that appears when the lock cannot turn as required. The Nuki motor-blocked troubleshooting page does not specify a particular Smart Lock model. Nuki lists door resistance or an obstruction among possible causes and recommends checking whether the door can be locked manually without excessive force and checking the battery. Nuki’s recalibration suggestion applies to the case where the door can be locked manually without much force; if there is resistance, it should be removed first. This is a lock fault indication, not a door-magnet detection method. The message alone does not establish that the lock uses current sensing or any particular internal sensor.

Smart Lock 2.0 has separate documentation for its built-in door sensor (beta). This should not be confused with the external Nuki Door Sensor accessory documented for Smart Lock 3.0 and newer models.

- **Confirmed:** The Door Sensor documentation for Smart Lock 3.0 and newer models describes identifying door states through changes in magnetic field strength. The motor-blocked troubleshooting page describes a lock fault indication but does not specify a model. Nuki recommends recalibration when the door can be locked manually without much force.
- **Not established:** The specific hardware, algorithm, or threshold used internally to detect a blocked motor.
- **Official sources:** [Installation & setup of the Door Sensor](https://help.nuki.io/hc/en-001/articles/4402761161489-Installation-setup-of-the-Door-Sensor) · [Troubleshooting guide for the Door Sensor](https://help.nuki.io/hc/en-001/articles/4408430799761-Troubleshooting-guide-for-the-Door-Sensor) · [Resolve the Smart Lock’s “motor blocked” error](https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error)

## 02 | Detection Method Categories

### A. Magnet-and-Sensor Door-State Detection

Some products install a magnet and a sensor on opposing parts of the door assembly. They identify door state through changes in the relative relationship between the two as the door opens, closes, or remains ajar. The publicly documented detection descriptions differ between manufacturers:

- August DoorSense: The Connected by August / Yale Access troubleshooting section discusses the relationship between magnetic fields, door-state detection, and readings.
- Nuki Door Sensor: Nuki explicitly states that it measures magnetic field strength in closed, ajar, and open states. The Door Sensor documentation applies to Smart Lock 3.0 and newer models.
- SwitchBot Lock / Lock Pro: SwitchBot documents magnet installation and door-state functionality. The sensing-area location and installation-distance requirements are model-specific.
- Tedee Door Sensor: Tedee documents a paired sensor-and-magnet installation and door-state calibration; its public description involves measuring the distance between the sensor and magnet.

**Boundary:** These products do not necessarily share the same internal components, magnet layout, sensor position, or calibration process merely because they use a magnet. A manufacturer’s explicit reference to “magnetic field” or “magnetic field strength” must not automatically be applied to another brand.

### B. Lock Rotation Calibration / Position Recording

Some smart locks use an installation or recalibration procedure to learn the lock/unlock positions or the rotation range required for operation.

Officially documented examples in this reference:
- Tedee GO / PRO: Tedee describes calibration as establishing the rotation range required to lock and unlock the door.
- SwitchBot Lock / Lock Pro: SwitchBot describes calibration as recording the locked and unlocked positions.

**Boundary:** “Recording positions” or “learning a rotation range” is a description of the documented function. It does not prove the use of an encoder, magnetic angle sensor, Hall-effect device, or other specific internal hardware. Nor does it independently prove that the bolt has fully engaged.

### C. Abnormal Conditions and Troubleshooting

Official documentation from different brands includes abnormal indications or troubleshooting scenarios, such as Nuki’s “motor blocked” indication and SwitchBot Lock’s jamming troubleshooting and app-status mismatch guidance.

These documents establish that users may encounter the relevant abnormal conditions or status mismatches. They do not establish that every device actively reports a “Jammed” or “status synchronization” alert. SwitchBot’s relevant pages are user troubleshooting instructions; they do not, by themselves, establish that the device actively reports a Jammed or status-mismatch alert.

**Boundary:** An abnormal indication is product feedback or information described in troubleshooting documentation; it is not automatically a separate sensor category. Unless the manufacturer discloses the detection principle, do not label it as current sensing, torque sensing, or encoder-based jam detection.

## 03 | Installation Position and Structure

| Product / accessory | Officially documented installation relationship or location | Published requirement |
|---|---|---|
| August DoorSense | DoorSense is installed near the door frame and works with August Smart Lock | The Connected by August / Yale Access troubleshooting section discusses the relationship between magnetic fields and readings; August recommends calibration and open/close validation; if readings are inaccurate, the housing can be moved closer to the lock and recalibrated |
| Nuki Door Sensor | Sensor on the frame; magnet on the inside of the door; applies to Smart Lock 3.0 and newer models | 0.5–3 cm separation; the sensor edge farthest from the LED aligns with the lower edge of the magnet; calibrate in the app |
| Tedee Door Sensor | Sensor and magnet mounted on opposing parts of the door assembly | Calibrate using the closed-door and slightly open positions, then verify door-state changes as instructed; compatible with PRO, GO, and GO2 |
| SwitchBot Lock | Magnet paired with the lock body’s magnetic sensing area; sensing area located in the battery installation area | No more than 30 mm horizontal separation; no more than 95 mm vertical separation, measured with the height-adjustable mounting base fully extended; the white-marked face or its reverse side faces the lock’s installation area |
| SwitchBot Lock Pro | Magnet mounted on either side of the dial-knob assembly | Sensing area at the lower-left side of the dial knob; 20–40 mm horizontal distance; the magnet-installation page does not mention magnet orientation |

These dimensions are model- and manufacturer-specific. Do not transfer them between products. Actual installation should follow the latest official instructions for the exact model and door configuration.

<h2 id="truth-table">04 | Detection Logic and State Distinctions</h2>

The official documentation cited on this page covers the following different state or information categories:

| State dimension | What it represents | What it does not independently prove |
|---|---|---|
| Door state: Open / Closed / Ajar | Door-leaf position relative to the frame, or the state identified by a door sensor | Whether the bolt is extended |
| Lock state: Locked / Unlocked | The locked/unlocked state reported by the smart lock | That the door leaf is closed or meets a security requirement |
| Rotation position / calibration state | A learned rotation range or position reference | That the actual mechanical bolt position has been independently verified |
| Fault indication: Motor blocked, etc. | A lock fault indication or troubleshooting scenario described in official documentation | That a specific current, torque, or other sensor is used internally |
| App status does not match the real-world condition | A mismatch between the app display and the actual lock condition; SwitchBot provides relevant troubleshooting guidance for Lock | That the device necessarily generates a separate, active “status synchronization fault” alert |

**Important distinctions:**
- A closed door does not necessarily mean the lock is locked.
- A lock reporting “locked” should not be used to infer that the door is closed unless there is separate door-state evidence.
- Completion of calibration means that the product’s defined calibration procedure has completed; it is not, by itself, independent proof of bolt engagement.
- Official troubleshooting instructions do not replace physical inspection of the door, lock, and installation.

<h2 id="sensor-comparison">05 | Cross-Product Comparison</h2>

| Brand / product | Door-state detection | Lock-position calibration | Fault feedback / notes |
|---|---|---|---|
| August Smart Lock + DoorSense | DoorSense door-state detection; the Connected by August / Yale Access troubleshooting section discusses the relationship between magnetic fields and readings | Lock and DoorSense can be calibrated together | Changes in the magnetic environment may affect readings; August recommends moving the housing closer to the lock and recalibrating |
| Tedee Door Sensor (compatible with PRO, GO, and GO2) + GO / PRO | Separate Door Sensor; public documentation describes distance-based sensing between the sensor and magnet and door-state calibration | GO / PRO have a lock rotation-range calibration procedure | Door-state calibration and lock rotation-range calibration are different procedures |
| SwitchBot Lock | Magnet-based door-open/closed detection | Records locked/unlocked positions | Official jamming, battery, and recalibration guidance; separate troubleshooting for app status not matching the real-world condition, with App 8.4+ and firmware 6.8+ requirements |
| SwitchBot Lock Pro | Official door-state viewing and magnet-installation instructions | Records locked/unlocked positions | Magnet horizontal distance: 20–40 mm; the magnet-installation page does not mention magnet orientation; do not automatically transfer Lock-only fault statements |
| Nuki Smart Lock + Door Sensor | Door Sensor installation and troubleshooting documentation applies to Smart Lock 3.0 and newer models; identifies door state through magnetic field strength in different door states | The motor-blocked page does not describe lock-position calibration | The motor-blocked page does not specify a Smart Lock model; the recalibration suggestion applies where the door can be locked manually without much force, and resistance should be addressed first; Smart Lock 2.0’s built-in sensor (beta) is different from the external Door Sensor |

## 06 | Open Questions and Undisclosed Information

The following points are not inferred without supporting evidence:

1. Whether each brand’s lock body uses an encoder, Hall-effect sensor, magnetic angle sensor, or another position-detection component.
2. How each brand converts motor operation, rotational position, or mechanical resistance into abnormal indications such as Jammed or Motor blocked.
3. Whether each brand measures actual bolt extension, and whether it has bolt-position feedback independent of rotational position.
4. Quantified effects of different door thicknesses, frame structures, cylinder types, multipoint mechanisms, and door deformation on detection accuracy.
5. Sensor sampling rates, thresholds, filtering, error ranges, and fail-safe behavior.

**Current conclusion:** Official documentation confirms that several smart-lock products identify door state through paired magnet-and-sensor arrangements and use lock calibration to establish a reference for locked and unlocked positions. The publicly disclosed descriptions of the detection basis differ between manufacturers. The available public documentation is not sufficient to reconstruct each brand’s complete internal sensor architecture or algorithms.


<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">Branch 3: Torque &amp; Kinematics</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Master Index</a> &middot; <a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline;">Data Confidence Framework</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/en/torque-current-estimate" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; Previous Step</a>
  <a href="/en/drive-protection" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">Next: 5. Safety & Compliance &rarr;</a>
</div>
