---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - 'With contact_hits on, a player''s blow lands on the first thing the drawn weapon touches, judged tick by tick against where everybody stood on that player''s screen: the verdict names who was touched, a comrade or a start inside anybody blocks it without harm, and a hit on the first tick of the strike is told on that tick'
  - A blow judged late (high delay) gives the same verdict as the same blow judged tick by tick
  - 'A soldier''s blow that touches a player''s avatar is judged anew by touch against the guard, facing and place that player had on their own screen: a guard raised blocks it, a guard dropped lets it hit, a step out of reach makes it miss'
  - A comrade's blow that is stopped on an avatar never tells that player that they are struck, and a blow left to the host still marks its striker as stopped
  - A striker whose drawn weapon is not in the first slot deals and tells of the right weapon
  - The host's save carries what this adds, through a resume in the middle of a strike and through edited content; the wire format does not change; with contact_hits off nothing changes (net:hash); the host's tick stays in its budget with the players of battle-coop-paced-1t
---

# task/player-rewind-contact

## Purpose
Blows struck by players, and blows struck at them, are decided by what the drawn weapon touches (D-ENMXGY6ZVKDLQPSP), as soldiers' blows already are behind `contact_hits`, and still by what the player saw on their own screen.

## Scope
In: `core/net/{rewind,fight,snapshot,room}.pmr` and their tests, `world::Blow` and what fills it in `core/battle/sim.pmr`, the host's part of the save
Out: how a stop without a guard is drawn (Task 6 of the slice), switching `contact_hits` on (Task 7), aiming a blow up and down (`B-3KDWCCLV7T4LXUMF`)

## Context & constraints
- Step 5 of the slice's PLAN; the design is section 3.3 of the shelf's `m2-drive-handoff/s-contact-hits-plan-REPORT.md`, whose version numbers are old.
- Soldiers' blows land by touch since `59ba55fa` (`core/battle/strikes.pmr`, `sim::land_touch`); players must be judged by the same rules, a start inside a comrade included (the owner, 2026-12-30).
- `contact_hits` stays off on main.


## Next
A coder works on it in `player-rewind-contact` (from `ccb2deb7`). Then review, the gates on the merged code, and landing with `contact_hits` still off.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
