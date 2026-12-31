---
date: 2026-12-28
read_if:
  - adding or updating testdata battle overlays that edit melee.json or call Content.load
refs:
  - core/battle/content.pmr#Content.load
  - core/shapes/units.pmr#Units.load_hashed
---

# L-U6462776PRGHAQIT Provide sibling render content in custom battle testdata overlays that modify melee blows

## Observation
Once Content.load loads and hashes render shape documents through core/shapes/units, custom battle test overlays that add or rename blows in melee.json fail validation if they inherit the shipped render directory without matching rig poses.

## Why it matters
Content.load enforces full weapon-to-rig blow parity with no silent fallback so broken mod content is refused immediately. Any testdata overlay altering melee blow sets must ship a matching sibling render directory (or keep blow sets aligned with shipped rigs) rather than expecting Content.load to skip shape validation.
