---
status: accepted
importance: structural
date: 2026-12-25
read_if:
  - you change formation dimensions, marching kinematics, casualty compaction, contact wrap, or Wire/Save formation layout
refs:
  - core/battle/world.pmr#Formation
  - core/battle/orders.pmr#Aim
  - core/battle/company.pmr#step
  - core/battle/sim.pmr#seek
  - core/save/header.pmr
  - content/battle/companies.json
---

# D-R2I3PI5SLS7CJUJK Fluid formations reshape on orders, shift laterally in place, compact across files, and wrap on contact

## Context
Formations previously kept fixed spawn dimensions, wheeled and marched forward even for short sideways shifts, left hollow gaps after casualties, and left rear and wing soldiers standing idle when only a corner of a formation made melee contact.

## Decision
Allow move and reshape orders to change formation frontage and optional target facing through the shared order channel (Wire v18, Save v19), latch turn-in-place lateral shifts for short sideways moves, compact casualties across ranks and files with a path-compressed O(M) donor pass preserving a complete-rank floor, and spur unengaged soldiers in contacting formations to wrap around the engaged enemy footprint within a discipline-scaled slot-centered leash while withdrawing cleanly on March orders.

## Why
Keeping reshaping, lateral shifts, compaction, and contact wrap inside the content-driven formation brain and shared order channel preserves player/AI parity (D-4V36OLH2HLC3LFL4), mod-pack configurability (D-IXVTAKKSGLMVXCRF), multi-thread determinism, and bounded O(M) per-tick cost at 5,000 agents, avoiding rigid box behaviour without collapsing disciplined lines into unstructured brawls.

## Consequences
All formation profiles in content/battle/companies.json must declare the fluid-formation parameters, Save v19 persists runtime columns, ordered_columns, min_compact_ranks, march_mode, and target_facing, and future formation mechanics must preserve heading-invariant slot bounds inside the field.
