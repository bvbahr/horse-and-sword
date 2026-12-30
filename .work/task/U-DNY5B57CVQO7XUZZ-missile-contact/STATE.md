---
phase: execute
parent: U-7JYCORBLMYU3K643
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A leg of flight is tested against a posed fighter's body, horse and shield, at rest or raised, on foot, mounted or pinned, and gives the earliest solid with a tie-break that no scan order changes
  - Every cheaper bound agrees with an uncut brute-force oracle bit for bit, and the hits agree with where melee contact places the same solids in the world
  - mise run check passes
---

# task/missile-contact

## Purpose
Say whether, where in the tick, and on what a missile lands, by the drawn shapes that melee contact uses (`D-RPXTEBYEFLLWUSEA`).

## Scope
In: the test of one leg of flight against one posed fighter, its cheaper bounds, and the brute-force oracle that proves them.
Out: the walk of the grid that finds the fighters near a missile, damage, and anything in the runner, which come with the wiring.

## Context & constraints
- The design turns a target into its frame once. A mounted target now has two frames, the rider's and the horse's, and its pinned arm is solved for each yaw (`D-ENMXGY6ZVKDLQPSP`, `core/battle/contact.pmr#follow`), so the test follows that instead.
- A bound must be proven never to lose a hit, and by an oracle, since a digest cannot show it (`L-SAG26UYNULBIZRSI`).
- Needs the missile kinds of `U-QKDKX5MEW6SBPU4E` for `radius_m` and `shield_stops`.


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
