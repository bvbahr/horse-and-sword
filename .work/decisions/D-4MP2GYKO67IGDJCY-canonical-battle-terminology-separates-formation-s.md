---
status: accepted
importance: structural
date: 2026-12-25
read_if:
  - you add or rename battle formations, formation shapes, Layer 2 drill profiles, content keys, or campaign company concepts
refs:
  - core/battle/world.pmr#Formation
  - core/battle/content.pmr#Shape
  - core/battle/content.pmr#DrillProfile
  - core/battle/drill.pmr#step
  - content/battle/drills.json
  - content/battle/formations.json
---

# D-4MP2GYKO67IGDJCY Canonical battle terminology separates Formation, Shape, and DrillProfile

## Context
Early Layer 2 battle code used company terminology (company.pmr, companies.json, CompanyProfile, Formation.company) alongside Formation for the tactical unit and formations.json for slot geometry. That collided with the owner's canonical term Formation for tactical bodies on the battlefield and reserved company ambiguously across battle tactics and campaign mercenary bands.

## Decision
Use Formation exclusively for the live tactical body on the battlefield, Shape (content/battle/formations.json) for slot geometry and frontage layout, and DrillProfile (core/battle/drill.pmr, content/battle/drills.json, JSON key drill) for Layer 2 formation behaviour parameters. Reserve company for in-world campaign mercenary organisations and UI flavour rather than battle simulation entities or keys.

## Why
Separating live tactical entity (Formation), spatial layout (Shape), and tactical discipline/behaviour (DrillProfile) avoids overloading formations.json and eliminates dual company/formation naming across core, content, save, client, and bench modules. Alternatives—keeping company for Layer 2 profiles or collapsing drills into formations.json—either preserved the terminology split or conflated geometry presets with troop behaviour profiles.

## Consequences
New battle content schemas, modules, tests, and AI or client symbols must use formation for runtime units, shape for geometry presets, and drill for Layer 2 behaviour profiles; legacy company JSON keys fail closed as unknown keys. Existing drill profile ID strings (professional_line, levy_mob, cavalry_wing, brawl, rabble_line) stay unchanged so Save v22 binary layout remains intact while Content.digest guards against mismatched pre-rename saves.
