---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A design on paper says how a player picks one of four ways to strike and to guard, how it reads on the bodies, what soldiers do, what a fighter without a shield guards with, and what the wire and the save carry; the owner has answered its open questions
  - A sword strikes high, low, from the right and from the left, each a blow of its own with a guard that stops it; the spear keeps its two
  - A fighter without a shield can guard, and the bodies show it
  - Soldiers strike and guard in all the ways their weapon has, drawing among the open ones alike, so no side is struck far more often
  - A slash that is stopped is drawn stopping at the guard, and one struck in the ranks does not pass through the comrade beside
  - check, net:hash (renewed), save:resume and smoke pass on the merged result, and the tick stays within its budget at 5,000 soldiers
  - 'Feel (owner): in the playtest they can read and stop blows from all four ways, or say what to change'
---

# slice/s-four-aims

## Purpose
Let a sword strike high, low, from the right and from the left, each with a guard that stops it, for players and soldiers alike, as the owner chose on drive-calls/2026-12-22e-elbows (2026-12-22).

## Scope
In: the design and its sheet; the melee's rules and content for four aims; the player's input for picking a side; what soldiers strike and guard; guards without a shield; the slashes' poses and the four guards' poses; the wire and the save.
Out: a side blow for the spear (the owner: no); a slash that hits two foes; blows that hurt only what they touch (B-OWVAOEYG3K3XGGDS); items and their qualities (B-5VK4R2P7MUIQW2X3), whose design says who carries a shield.

## Context & constraints
- The owner's answer: "four-ways", with "we must take into account that sometimes the combatants might not have shields".
- What the sheet told them: four ways to strike and four guards; the side is picked with the key you step sideways with, held as you strike; blows slower, about 450 ms instead of 300.
- The first four directions failed: the owner stopped 0 of 19 blows, which took 200 ms, showed as bars and were guarded with the arrow keys. They then asked for chop and thrust only (D-PJ3KAXDGXPFP5N3U, which this slice supersedes when it is built).
- Today W, A, S and D also strafe while a blow is drawn back or a guard is up (D-2TVDGNTQUKDEOZSP), so the same key would both step and pick a side.
- core/battle/melee.pmr#pick strikes at the first aim a guard leaves open; with more than two it must draw among the open ones, or one side is struck far more often.
- A slash as the study draws it goes on through the shield and the face behind it when it is stopped, and the one from the right passes through the comrade beside in the ranks.
- The study's headless trial of four aims for all (pace.log in the study's folder): in the first 600 ticks about 2,020 fallen against 1,840 today, and 1,850 with a wind-up of 450 ms.
- From behind, the player's own figure hides a foe's low blow (B-5QZSLGYWTIX552OL).

## Next
Write DESIGN.md, have it reviewed, and put its open questions to the owner on a sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
