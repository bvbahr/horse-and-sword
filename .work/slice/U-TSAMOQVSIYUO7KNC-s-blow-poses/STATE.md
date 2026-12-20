---
phase: finalize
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

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Poses per direction, as content, from the received melee state: 5917169 (content/render/poses.json, client/poses.pmr, client/pose.pmr, client/served.pmr); the review fixes end the strike on the landing tick (`strike_share` of the wind-up) and pay trig only while a limb blends. Tests: client/poses_test.pmr loads poses.json against bodies.json and melee.json, checks the phase boundaries (rest, mid raise, strike start, landing, recovered) and that spins match turns, and refuses an unknown direction, an unknown limb, empty rig and limb ids, a carrier listed late and a strike as long as the wind-up; client/pose_test.pmr checks a still limb places blocks as at rest. `mise run check` passes.
- Tuning sheets at 2b6d27a's timing, one soldier per direction (high, left, right, low) through half raise, strike start, landing, guard, rest: /scratch/agent2/horse-and-sword/U-TSAMOQVSIYUO7KNC/shots/pose-{sword,swordtop,spear,spearside}.png.
- Follow camera, render_gate_melee at 2b6d27a, bars moved out of view in a content copy: shots/melee-nobars/ (grid shots/melee-nobars.png); with bars: shots/melee-bars/ (grid shots/melee-bars.png). Without bars a player reads who thrusts (spears level at the camera), who winds up and who guards (shield up or aside); the direction reads only partly at the follow camera's distance in a packed spear crowd, plainly in the close sheets.
- Posing cost, base client (eb63f8e on its own content) against 2b6d27a, run in pairs on gpc21 (release, offscreen, p50/p99 ms; load1 6.3-4.1 for the melee pairs, 3.2-1.4 for the crush pairs): melee tiered pose 0.30/0.48 -> 0.29/0.45; melee full pose 0.45/0.58 -> 0.37/0.57 (17.4k blocks); crush tiered pose 0.79/1.65 -> 0.76/1.34; crush full pose 1.61/2.36 -> 1.21/1.79 (66.5k blocks), whole army in view 2.22/2.46 -> 1.70/2.07. Frames: crush full 2.47/4.51 -> 2.28/4.78, melee full 1.14/2.33 -> 1.09/2.98. Posing with the limbs costs no more than before (18-26 ns a block).
- Render gate on gpc21 at 2b6d27a (`mise run bench:gate -- render`, results in bench/results/gate.jsonl; before it load1 1.73, RTX 3080 Ti 99 % at 209 MiB with no compute apps; after load1 1.17): render-gate-follow within (p50 2.56, p99 5.83; load1 rose to 13.4 during it), render-gate-full within (2.05/3.80), render-gate-crush within (1.47/2.79); render-tiered (0.58/1.58) and render-gate (0.86/1.90) voided as noisy, load1 rising to 9.3 during the latter.

- smoke, net:hash (1 and 4 threads agree, tick 1200 0x7c60637af4c8a0b1) and save:resume (300 of 300 ticks, saves the same 1964200 bytes) pass at 5917169.
- Merged as 36da6b8 after an Opus review (three medium: strike after the landing, posing cost on far tiers, no tests), one fix round (2b6d27a) and a verification that found all fixed (two lows to the backlog). check, smoke, net:hash, save:resume pass on the merged main (hash 0x7c60637af4c8a0b1 at tick 1200, 1 and 4 threads; 300 of 300 resume ticks). Render gate at 2b6d27a: follow, full and crush within; render-tiered and render-gate voided as noisy (load rose to 9-13), to be rerun on main with the banners.
- The owner's look call, drive-calls/2026-12-20n-blow-poses: close: guards, too telegraphed, keep the shield's face within about 15 to 20 degrees of the front (high and low positions may stay), and a spear should thrust high (overarm) and low (underarm); crowd: remove the bars and improve how the bodies read in later rounds. Both went into s-chop-thrust's item B-JCYXGGWCA23QXQ27; couched lances and braced pikes to B-3G3MYWJ3FFC35SHS. The render gate's render-tiered bench voids on every run (B-2LJRAY4TEP5LX45A); the benches that yield a verdict were within on gpc21.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: blow poses are keyed by the melee direction's name (a new blow kind, as chop or thrust, is new direction records in poses.json), the strike ends on the blow's landing tick (the last `strike_share` of the wind-up) so the verdict shows as the blade lands, and a rig is per body (a body in one rig at most; a tier whose form names no limbs is posed still)
- [x] backlog: limbs snap on a guard change and on a new blow during recovery; the margin shrinks with the 300 ms wind-up of s-chop-thrust
- [x] backlog: stub (army) scenarios never check limb names, since they load no poses
- [x] backlog: spin_of works out the sines for limbs a blow leaves idle (they keep the held pose's turn) while the blow runs
- [x] backlog: no test checks a known turn's placement (only that a still limb places as at rest)
- [x] backlog: Poses.still's strike_share and recover_s are values in code, unused while it has no rigs
- [x] backlog: the avatar bodies of s-banners-avatars and the bannerman have no limb tags or rig, so they do not pose
- [x] backlog: at the follow camera's distance the blow's direction reads only partly in a crowd; bigger poses, or the owner's call on s-chop-thrust's kinds
- [x] learning (performance): turning limbs adds no measurable posing cost over the 20-26 ns a block (gpc21, paired runs, crush full 66.5k blocks: 1.61 -> 1.21 ms p50), as held poses keep their matrices from load

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 poses as content (content/render/poses.json, client/poses.pmr): rigs of limbs (arm, weapon on arm, shield) per body, wind-up, strike and guard turns per melee direction; blocks name their limb in bodies.json; the served melee state (blow, wound, time since landing, guard) drives them in client/pose.pmr; sword chops, spear and lance thrusts
- 2026-12-20 review fixes: the strike ends on the landing tick (strike_share), far tiers with no limb blocks pose still, held poses keep their spins from load, empty ids refused, tests for poses and placing
- 2026-12-20 posing cost paired against the base, render gate (follow, full, crush within; tiered and gate voided as noisy), shots at the new timing
- 2026-12-20 phase execute → finalize
- 2026-12-20 owner's look call applied to s-chop-thrust's item
