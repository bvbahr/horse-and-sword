---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A blow's wind-up and strike, and a held guard, show in the posed body of the agent making them, per direction, from the melee state the client already receives; the poses are content
  - Shots of a melee from the follow camera show wind-ups, strikes and guards that read without the bars
  - The render gate holds on gpc21 with the poses
  - The owner judges the poses on a sheet with the shots
---

# slice/s-blow-poses

## Purpose
Players read a blow from the body that makes it: wind-ups, strikes and raised guards drawn on the soldiers and avatars from the melee state the sim already keeps

## Scope
In: poses for wind-up, strike and guard per direction on the posed bodies (client/pose.pmr), driven by the melee state in snapshots; pose content; shots; the render gate
Out: changing melee rules or timing (s-chop-thrust); removing the bars (s-chop-thrust)

## Context & constraints
Melee is directional with a wind-up (D-FS6BUG4M7H6CJYBH); the client receives each agent's blow and guard state for the telegraph (content/render/telegraph.json). The owner asked for chop and thrust and a 300 ms wind-up (B-JCYXGGWCA23QXQ27, s-chop-thrust next), so poses should key off blow phase and direction and take a new blow kind without rework. Posing costs 44 ns a block (L-TCFLOCUJEL6IB7JO).


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Shots of a melee from the follow camera without the bars, posing cost after, the render gate on gpc21, smoke, net:hash, save:resume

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
- 2026-12-20 poses as content (content/render/poses.json, client/poses.pmr): rigs of limbs (arm, weapon on arm, shield) per body, wind-up, strike and guard turns per melee direction; blocks name their limb in bodies.json; the served melee state (blow, wound, time since landing, guard) drives them in client/pose.pmr; sword chops, spear and lance thrusts
