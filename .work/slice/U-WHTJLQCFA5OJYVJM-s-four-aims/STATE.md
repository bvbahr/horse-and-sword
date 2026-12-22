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
awaiting: owner
awaiting_since: 2026-12-22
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
- The study's headless trial of four aims for all (pace.log in the study's folder): in the first 600 ticks about 2,020 fallen against 1,840 today, and 1,850 with a wind-up of 450 ms. That study gave the spear four ways too; DESIGN.md's 1,927 and 1,761 leave it its two, so both are right.
- From behind, the player's own figure hides a foe's low blow (B-5QZSLGYWTIX552OL).

## Next
Hold: The owner answers the five questions on drive-calls/2026-12-22f-four-aims/four-aims.ask.json

1. The owner answers the sheet on the shelf, drive-calls/2026-12-22f-four-aims/four-aims.ask.json. Five questions: picking the side, changing a drawn blow, stepping while guarding, no shield, the slash in the ranks.
2. Write their answers into DESIGN.md, then build in its order: first take main and rerun the trial fights, since main now has s-elbows and the owner's company-brains (2026-12-22). Start the poses from the scripts in gpc21:/scratch/agent2/horse-and-sword/U-UW7AQ2UYUXITPZHB/work (README.md there), check each blow in the ranks (B-FVPBO7OS4SDUNMIY), and delete that folder when this slice closes.
3. The owner plays after step 3 of the design, with `mise run run:spar` on main and the HUD's `practice` level, before steps 4 and 5 are built.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The design on paper: DESIGN.md (2026-12-22). An independent review found 18 points, 2 of them high, and its second look found them settled and named five more, one medium; those are worked in, in its words, and it has not looked again. The review stands beside the sheet. The owner has not answered its questions, so its criterion stays open. No game code has changed.
- Headless trials on a patched copy of the rules, seeds 20261220 to 20261222, no players; scripts and logs in /scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/study/trial. The two cases the elbows study also ran give its numbers exactly.
  - Fallen of 5,000 in 600 ticks (20 s), mean: today 1,839; four ways at 300 ms 1,927; at 450 ms 1,761; at 600 ms 1,667. Co-op battle over 3,600 ticks: 3,211 today, 2,977 at 450 ms.
  - The sword's ways with today's `pick`: high 36 %, left 28 %, right 18 %, low 18 %; drawn among the open ones: 25 % each.
  - Blows stopped: 32 % today, 27.5 % with four ways at 450 ms.
  - One side without shields, its fallen against the other's in 600 ticks: guard 90° wide ×1.08, 60° ×1.20, 40° ×1.27; a quarter of a blow leaks ×1.13, half ×1.27; no guard ×1.48. In 1,800 ticks: 60° ×1.34, a quarter ×1.21. All with four ways at 450 ms (the log's shares per way on the "west arc" lines are mislabelled).
  - Processor time a tick, least of seven runs, one thread: 3.05 ms today, 3.03 with four ways at 450 ms. The host was busy, so this says only that no cost shows.
- Geometry of the slash from the right, a comrade 1.0 m beside and standing still: 72 % of the blade passes through them when it swings wide, none when it goes over the head (22 % at 0.9 m).
- The review's angle checked against the code (`client/follow.pmr#view`, `content/render/cameras/follow_avatar.json`): a foe 1.1 m away under the crosshair stands 35° aside of the avatar's facing at the starting zoom and 39° at the closest; at 1.7 m 22° and 24°. Computed, not played.
- Pictures looked at one by one, in the sheet's folder: the four guards without a shield with sword and spear, close by and from the starting camera, the left and right guards with a shield, the four ways at mid wind-up, the ranks. The right guard with a shield sits before the chest instead of at the side. From the starting camera the stab and both low guards are almost hidden behind the own figure.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: four ways to strike and to guard; the side by the step key held at the press, the way fixed there; supersedes D-PJ3KAXDGXPFP5N3U and amends the feint of D-2TVDGNTQUKDEOZSP (once the owner has answered and it is built)
- [ ] decision: a guard without a shield stops whole blows on a narrower front; "has a shield" is the one fact the rules know (once the owner has answered)
- [ ] learning: from the starting camera the own figure covers a foe's body, so a blow or a guard is told only by what stands above or beside the helmet
- [ ] learning: a soldier that strikes at the first open aim prefers it twofold once there are four; draw among the open ones
- [ ] learning: the camera stands to the avatar's right, so a foe under the crosshair within a sword's reach is 35 to 39° aside of the avatar's facing; an arc narrower than that misses the foe aimed at
- [ ] learning: a blow read at the draw and again at the release is answered 58 times in 100 at a chance of 35; asking with the draw's tick again gives the same answer
- [ ] backlog: the host takes an avatar's guard as of its player's screen but its facing and place as of the landing tick (core/net/fight.pmr#judge_strikes), so in every game, more over a network, a guard raised at the last moment may still face the old way; read from the code, not played (fixed by step 2 of DESIGN.md, or before it)
- [ ] backlog: a foe's stab and low guard cannot be read from behind the own figure; four ways make it matter more (belongs to B-5QZSLGYWTIX552OL)
