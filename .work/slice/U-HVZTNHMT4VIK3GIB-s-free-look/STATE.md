---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - The mouse turns the view without a held button, in battle
  - The player can switch between first person and third person
  - Giving orders to ground under the cursor still works in both views
---

# slice/s-free-look

## Purpose
The mouse looks freely in battle, in first and third person, so melee can later be aimed by where the player looks (M2 step 2)

## Scope
In: mouse look without a held button (the cursor captured in battle), a key to switch first and third person, ordering at the view's centre or a freed cursor, the controls card's bindings, keys and sensitivity as content.
Out: aiming melee by pitch (s-chop-thrust), the art merge (s-art-merge).

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-KVL6L6OOC7KQ6LUW Free mouse look, in first person and third person

### Why
The owner wants the mouse to look freely, and both a first-person and a third-person view; melee is aimed by where the player looks, so the camera comes first.

### Done-when
- The mouse turns the view without a held button, in battle
- The player can switch between first person and third person
- Giving orders to ground under the cursor still works in both views

### Notes
From the owner's melee feel sheet (drive-calls/2026-12-20-melee-feel, telegraph-fixes): "we need to fix the camera: the mouse should be free-look and we should support first person as well as the third person perspective". Today the right drag turns the camera (s-avatar-control).


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
