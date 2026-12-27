---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you change individual soldier combat AI, brains.json, or troop ranged behaviour
  - you change friendly-fire restraint, ranged targeting, or formation ranged orders
refs:
  - content/battle/brains.json
  - core/battle/brain.pmr#BrainStyle
  - core/battle/brain.pmr#BrainProfile
  - core/battle/brain.pmr#SkillMod
  - core/battle/sim.pmr#steer
  - core/net/uplink.pmr#OrderKind
---

# D-FVIQ5YUNTRIAS6VZ Weapon-driven ranged AI with optional brains.json ranged section

## Context
Owner scope calls in drive-calls/2026-12-27a-archers/archers.answers.jsonl established that bows arrive first with limited data-driven quivers, arrows hit whoever they touch, AI archers hold fire into melees containing friends unless explicitly ordered to shoot that formation, and future throwing weapons and mounted archers must fit cleanly on the same foundation. D-PQKRP7TP742ZRI5A placed melee combat brains in brains.json and noted in its consequences that future ranged troops would extend BrainStyle with Skirmisher and Archer.

## Decision
Keep BrainStyle strictly for melee and manoeuvre behaviour and add an optional ranged section to BrainProfile in content/battle/brains.json, required fail-closed when a troop carries any ranged weapon and forbidden otherwise. Drive shooting, sidearm hysteresis, lead solving, and friendly-fire restraint from the soldier's equipped weapons and brains.json ranged parameters rather than unit names or melee BrainStyle variants. Keep muzzle clearance always active and restrict line-of-fire override strictly to shots aimed at the formation's ordered shoot target, clearing the override automatically whenever that target falls, becomes invalid, or is replaced by another order. Extend formation orders with ShootFormation and FireMode so commanders can deliberately focus fire through a melee or hold fire, and derive commander ranged capability from equipment rather than troop identifiers.

## Why
Extending BrainStyle for ranged roles couples melee fighting style to ranged equipment and causes combinatorial churn across levy bowmen, retainer archers, shielded skirmishers, and future mounted archers. Keeping troop behaviour weapon-driven and content-driven satisfies D-IXVTAKKSGLMVXCRF without hidden tier flags (D-KFSHJL3IKMMU7E5P), preserves D-PQKRP7TP742ZRI5A's melee brain structure intact, and prevents stale formation overrides from authorizing friendly fire against fallback targets.

## Consequences
Replaces only D-PQKRP7TP742ZRI5A's outdated future-consequence note about adding Skirmisher and Archer variants to BrainStyle without superseding its accepted melee-brain decision. Future javelin skirmishers, crossbows, and mounted archers reuse the same BrainProfile ranged section and commander capability detection.
