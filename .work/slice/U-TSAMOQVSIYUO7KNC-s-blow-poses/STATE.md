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
Once the lead frees the GPU host: posing cost after the review fixes (render_gate_crush and render_gate_melee, tiered and full) and `mise run bench:gate -- render` on gpc21; then fresh melee shots for the owner's sheet (the strike now ends at the landing)

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Poses per direction, as content, from the received melee state: 5917169 (content/render/poses.json, client/poses.pmr, client/pose.pmr, client/served.pmr); the review fixes end the strike on the landing tick (`strike_share` of the wind-up) and pay trig only while a limb blends. Tests: client/poses_test.pmr loads poses.json against bodies.json and melee.json, checks the phase boundaries (rest, mid raise, strike start, landing, recovered) and that spins match turns, and refuses an unknown direction, an unknown limb, empty rig and limb ids, a carrier listed late and a strike as long as the wind-up; client/pose_test.pmr checks a still limb places blocks as at rest. `mise run check` passes.
- Tuning sheets, one soldier per direction (high, left, right, low) through half raise, wound up, strike, guard, rest: /scratch/agent2/horse-and-sword/U-TSAMOQVSIYUO7KNC/shots/pose-{sword,swordtop,spear,spearside}.png (at 5917169's timing).
- Follow camera, render_gate_melee, bars moved out of view in a content copy: shots/melee-nobars/ and shots/melee-a.png; with bars: shots/melee-bars/ (5917169). Without bars a player reads who thrusts (spears level at the camera), who winds up and who guards (shield up or aside); the direction reads only partly at the follow camera's distance in a packed spear crowd, plainly in the close sheets.
- Posing cost before / after 5917169 (gpc21, release, offscreen, p50/p99 ms; loads 0.4-1.7 before, 1.3-2.5 after, so noisy): melee tiered pose 0.30/0.42 -> 0.31/0.46; melee full pose 0.45/0.54 -> 0.41/1.03; crush tiered pose 0.77/1.88 -> 0.83/1.42; crush full pose 1.56/2.37 -> 1.36/1.95 (67.6k blocks). No measurable rise. To be measured again after the review fixes.
- smoke, net:hash (1 and 4 threads agree, tick 1200 0x7c60637af4c8a0b1) and save:resume (300 of 300 ticks, saves the same 1964200 bytes) pass at 5917169.
- Render gate: not yet taken; a run at 5917169 was stopped at the lead's word (another gate shared the GPU, load 10.4, its first bench voided as noisy).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: blow poses are keyed by the melee direction's name (a new blow kind, as chop or thrust, is new direction records in poses.json), the strike ends on the blow's landing tick (the last `strike_share` of the wind-up) so the verdict shows as the blade lands, and a rig is per body (a body in one rig at most; a tier whose form names no limbs is posed still)
- [ ] backlog: limbs snap on a guard change and on a new blow during recovery; the margin shrinks with the 300 ms wind-up of s-chop-thrust
- [ ] backlog: stub (army) scenarios never check limb names, since they load no poses
- [ ] backlog: Poses.still's strike_share and recover_s are values in code, unused while it has no rigs
- [ ] backlog: the avatar bodies of s-banners-avatars and the bannerman have no limb tags or rig, so they do not pose
- [ ] backlog: at the follow camera's distance the blow's direction reads only partly in a crowd; bigger poses, or the owner's call on s-chop-thrust's kinds
- [ ] learning (performance): turning limbs adds no measurable posing cost over the 20-26 ns a block (gpc21, crush full 67.6k blocks, measured at 5917169; to be confirmed after the review fixes)

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 poses as content (content/render/poses.json, client/poses.pmr): rigs of limbs (arm, weapon on arm, shield) per body, wind-up, strike and guard turns per melee direction; blocks name their limb in bodies.json; the served melee state (blow, wound, time since landing, guard) drives them in client/pose.pmr; sword chops, spear and lance thrusts
- 2026-12-20 review fixes: the strike ends on the landing tick (strike_share), far tiers with no limb blocks pose still, held poses keep their spins from load, empty ids refused, tests for poses and placing
