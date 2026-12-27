---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you change unit weapon slots, ammo pools, weapon swapping, or captain and bearer transitions
  - you change archery or throwing skills, weapon proficiencies, or edited-save ammo normalization
refs:
  - content/battle/items.json
  - content/battle/skills.json
  - core/battle/content.pmr#UnitKind
  - core/battle/world.pmr#arm
  - core/battle/skills.pmr#resolve
  - core/save/battle.pmr#get_world
---

# D-YMCWSZVFTLXPM4DD Multi-weapon carry with shared ammo pools, retained captain-bearer transitions, and Model C ranged skills

## Context
Archers need both a primary bow and a melee sidearm, limited quivers in base content with optional unlimited mod quivers, consistent behaviour when players take over or release rankers and standard bearers (D-RFKOGXCGXOYMT6HW, L-THJVU2UYSQ3XTF2T), and Model C skill integration for archery and later throwing (D-NI7THLLXTDZ7TRCR).

## Decision
Replace single-weapon unit definitions with bounded multi-weapon slots and shared finite ammo pools where all melee and unlimited ranged weapons share one sentinel representation with no pool allocation, while finite quiver weapons sharing a quiver share one pool and stack weapons own distinct pools. Retain the existing world::arm captain and bearer entry replacement model by enforcing fail-closed slot count, role, and finite-versus-unlimited pool-key parity across a troop's captain and ranker sets, preserving and clamping spent finite ammo across takeovers and keeping a standard bearer's dormant ranker ammo intact under the soldier's underlying ranker entry including across edited-content save remapping. Generalize weapon-family skill resolution to cover both melee and ranged families under Model C so broad archery and throwing skills scaled by proficiency modulate only person cadence, aiming dispersion, and AI tactical judgement while equipment base stats remain untouched.

## Why
Retaining world::arm avoids breaking save reconstruction, client member resolution, and captain identity while troop parity makes slot swaps, ammo clamping, and historical snapshot decoding unambiguous across every transition. A single internal representation for unlimited ammo prevents divergence between AI, player validation, and saves, and keying finite pools by source and missile identity lets edited saves survive pool reordering without refilling spent quivers or wiping dormant bearer ammo.

## Consequences
Two-handed weapons paired with shields fail closed in M3, finite ranged kits require a melee fallback weapon, and future throwing weapons and mounted archers plug directly into the same slot, shared-pool, and skill-family seams.
