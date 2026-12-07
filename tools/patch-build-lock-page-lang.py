# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 替换 s.engineeringMatrix 在 lockPage 中的各输出项为中英分支选择
replacements = [
    # shearLineClearance
    (
        "${escapeHtml(s.engineeringMatrix.shearLineClearance || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.shearLineClearanceZh || s.engineeringMatrix.shearLineClearance : s.engineeringMatrix.shearLineClearanceEn || s.engineeringMatrix.shearLineClearance) || 'N/A')}"
    ),
    # rentalOptimization.modificationType
    (
        "${escapeHtml(s.engineeringMatrix.rentalOptimization.modificationType)}",
        "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.modificationTypeZh || s.engineeringMatrix.rentalOptimization.modificationType : s.engineeringMatrix.rentalOptimization.modificationTypeEn || s.engineeringMatrix.rentalOptimization.modificationType)}"
    ),
    # rentalOptimization.notes
    (
        "${escapeHtml(s.engineeringMatrix.rentalOptimization.notes)}",
        "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.notesZh || s.engineeringMatrix.rentalOptimization.notes : s.engineeringMatrix.rentalOptimization.notesEn || s.engineeringMatrix.rentalOptimization.notes)}"
    ),
    # egressCompliance.description
    (
        "${escapeHtml(s.engineeringMatrix.egressCompliance.description)}",
        "${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.descriptionZh || s.engineeringMatrix.egressCompliance.description : s.engineeringMatrix.egressCompliance.descriptionEn || s.engineeringMatrix.egressCompliance.description)}"
    ),
    # mortiseReworkGuide
    (
        "${escapeHtml(s.engineeringMatrix.mortiseReworkGuide || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.mortiseReworkGuideZh || s.engineeringMatrix.mortiseReworkGuide : s.engineeringMatrix.mortiseReworkGuideEn || s.engineeringMatrix.mortiseReworkGuide) || 'N/A')}"
    ),
    # boltWireClearance
    (
        "${escapeHtml(s.engineeringMatrix.boltWireClearance || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.boltWireClearanceZh || s.engineeringMatrix.boltWireClearance : s.engineeringMatrix.boltWireClearanceEn || s.engineeringMatrix.boltWireClearance) || 'N/A')}"
    ),
    # electricalProfile
    (
        "${escapeHtml(s.engineeringMatrix.electricalProfile || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.electricalProfileZh || s.engineeringMatrix.electricalProfile : s.engineeringMatrix.electricalProfileEn || s.engineeringMatrix.electricalProfile) || 'N/A')}"
    ),
    # securityCertification
    (
        "${escapeHtml(s.engineeringMatrix.securityCertification || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.securityCertificationZh || s.engineeringMatrix.securityCertification : s.engineeringMatrix.securityCertificationEn || s.engineeringMatrix.securityCertification) || 'N/A')}"
    ),
    # doorSensorSpec
    (
        "${escapeHtml(s.engineeringMatrix.doorSensorSpec || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.doorSensorSpecZh || s.engineeringMatrix.doorSensorSpec : s.engineeringMatrix.doorSensorSpecEn || s.engineeringMatrix.doorSensorSpec) || 'N/A')}"
    ),
    # gearboxSpec
    (
        "${escapeHtml(s.engineeringMatrix.gearboxSpec || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.gearboxSpecZh || s.engineeringMatrix.gearboxSpec : s.engineeringMatrix.gearboxSpecEn || s.engineeringMatrix.gearboxSpec) || 'N/A')}"
    ),
    # representativeCities
    (
        "${escapeHtml((s.engineeringMatrix.representativeCities || []).join(' · '))}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.representativeCitiesZh || s.engineeringMatrix.representativeCities || [] : s.engineeringMatrix.representativeCitiesEn || s.engineeringMatrix.representativeCities || []).join(' · '))}"
    ),
    # keywaySpecification
    (
        "${escapeHtml(s.engineeringMatrix.keywaySpecification || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.keywaySpecificationZh || s.engineeringMatrix.keywaySpecification : s.engineeringMatrix.keywaySpecificationEn || s.engineeringMatrix.keywaySpecification) || 'N/A')}"
    ),
    # coldWeatherDerating
    (
        "${escapeHtml(s.engineeringMatrix.coldWeatherDerating || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.coldWeatherDeratingZh || s.engineeringMatrix.coldWeatherDerating : s.engineeringMatrix.coldWeatherDeratingEn || s.engineeringMatrix.coldWeatherDerating) || 'N/A')}"
    ),
    # handleSpringResistance
    (
        "${escapeHtml(s.engineeringMatrix.handleSpringResistance || 'N/A')}",
        "${escapeHtml((lang === 'zh' ? s.engineeringMatrix.handleSpringResistanceZh || s.engineeringMatrix.handleSpringResistance : s.engineeringMatrix.handleSpringResistanceEn || s.engineeringMatrix.handleSpringResistance) || 'N/A')}"
    )
]

for old_s, new_s in replacements:
    assert old_s in text, f"Target substring not found: {old_s[:40]}"
    text = text.replace(old_s, new_s)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build.mjs lockPage with localized engineeringMatrix fields!")
