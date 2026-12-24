---
created: 2026-12-23
---

# B-ANLBFXKR73JX2DYI Rename company terminology to formation behaviour

## Why
The owner prefers Formation over company as the game's canonical term (2026-12-23). Layer 2 currently uses `company.pmr`, `companies.json`, and `Formation.company` across ~25 files (`core/`, `content/`, `bench/`, `client/`, `core/save/`), which overlaps with active `m2-readable-melee` sibling slices.

## Done-when
- Rename `core/battle/company.pmr`, `content/battle/companies.json`, and `CompanyProfile`/`Formation.company` identifiers cleanly to formation behaviour/drill terminology (distinguishing formation shape/layout from formation behaviour/drill)
- Keep saves, content validation, and all tests passing

## Notes
TODO
