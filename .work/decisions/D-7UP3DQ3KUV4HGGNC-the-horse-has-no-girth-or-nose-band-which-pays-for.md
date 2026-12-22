---
status: accepted
date: 2026-12-22
read_if:
  - you add blocks to a rider, a horse or a corpse
refs:
  - content/render/bodies.json
  - client/scenario_test.pmr
---

# D-7UP3DQ3KUV4HGGNC The horse has no girth or nose band, which pays for the rider's forearms

## Context
A corpse holds at most 44 near blocks, and a rider and their horse share them. Bending arms added two.

## Decision
The horse gave up its girth and nose band. The owner chose to leave them off (drive-calls/2026-12-22i-elbows-everyone, 2026-12-22).

## Why
Two more blocks a corpse would add 12 MB to the room set aside for 100,000 agents, and two blocks to pose and draw for every rider.

## Consequences
Every mounted kind rides the one body, so all of them lost the straps. Anything new on a rider or horse up close has to replace something, or raise the limit for all.
