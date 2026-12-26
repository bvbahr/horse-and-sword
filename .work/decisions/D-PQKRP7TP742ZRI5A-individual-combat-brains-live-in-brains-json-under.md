---
status: accepted
importance: structural
date: 2026-12-25
read_if:
  - you change individual soldier combat AI, brains.json, or troop fighting behaviour
  - you add personal skills, actor proficiency, or ranged troop brains
  - you change cocking, feinting, foot turning, or mounted combat wind-up rules
refs:
  - content/battle/brains.json
  - core/battle/brain.pmr#BrainProfile
  - core/battle/brain.pmr#SkillMod
  - core/battle/sim.pmr#steer
  - core/battle/sim.pmr#resolve
---

# D-PQKRP7TP742ZRI5A Individual combat brains live in brains.json under shared player-AI combat rules

## Context
Before slice/s-soldier-brains, every soldier used one uniform melee rule with shared judgment keys in melee.json, snapped 180 degrees in a single tick on foot, never cocked or feinted, and stopped dead on horseback during lance wind-up.

## Decision
Move per-troop AI fighting judgment (read_chance, read_change_chance, see_chance, guard_hold_ms, guard_commit_ms, strike weights, ready-guard, riposte, feint, and charge parameters) into content/battle/brains.json referenced by units.json, keeping melee.json for shared physical combat rules. Route tactical judgment and guard timings through the pure brain::SkillMod seam with neutral defaults for future person-owned proficiency (slice/actor-skills). Reconcile player and AI combat constraints on shared mechanics: AI cocking and feinting reuse w.cocked, stance_share, release-time cooldown, and reads_change with zero snapshot wire additions; AI foot facing uses bounded foot_turn_deg_s; and mounted players and AI share mounted_swing_drive_share across simulation, rewind landing projection, and client prediction. Execute ShockCavalry charge-pass-breakoff-wheel strictly inside the Layer 2 Formation eff_leash envelope across both active and rear ranks, using a movement-first charge cycle without speed-based damage multipliers.

## Why
Keeping troop roles in mod-pack content (D-IXVTAKKSGLMVXCRF) without hidden tier multipliers (D-KFSHJL3IKMMU7E5P) makes rabble, levy spears, retainers, household guards, bare duelists, and shock cavalry fight readably differently while sharing fair mechanical limits with players (D-4V36OLH2HLC3LFL4). Keeping cross-agent threat reads pure in sim::steer and committing mutations serially in sim::resolve preserves 1t == 4t bit-identical determinism (L-E7Y7MYDA5E6ECSCN).

## Consequences
Future personal skills modulate brain::SkillMod without restructuring brains.json or sim.pmr. Future ranged troops (Skirmisher, Archer) extend BrainStyle once ranged weapons exist, and couched-lance impact multipliers remain decoupled for mounted-collision work.
