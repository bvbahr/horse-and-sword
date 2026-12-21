---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'Poses in content for each weapon''s blows (sword chop and thrust, spear overarm and underarm thrusts, axe chop) and the high and low guards: wind-up, strike landing on the blow''s tick, recovery'
  - Guards move less than s-blow-poses' and the shield's face stays within 20 degrees of the front, the high and low guards keeping s-blow-poses' positions
  - The telegraph bars and guard plates are no longer drawn, and their code and content are removed
  - Shots from close and from the follow camera of each blow and guard, and the render gate holds on gpc21
  - The owner judges the look on a sheet, which also asks whether looking up for overarm and down for underarm is how they meant spears
---

# task/t-chop-thrust-bodies

## Purpose
The new blows and guards read from the fighters' bodies, and the telegraph bars and guard plates go

## Scope
In: content/render/poses.json keyed by blow kind and by aim; the shield on its own limb, carried by an off arm, in bodies.json; the client's posing, units check and army fights; the telegraph's removal; close-up and follow-camera shots; the render gate on gpc21.
Out: the sim, the wire and the save (net:hash stays 0xc47beb1dadc456c0 at tick 1200); D-7CAS6HOYCL2TESCZ itself (its amendment is harvested); an axe body; the selection plates (B-OIBTWXRDZQXGHB4R).

## Context & constraints
The rules (c3afbf7) give each weapon the blow kind it strikes at each aim: sword chop high and thrust low, spear overarm high and underarm low, axe chop high only. The horseman fights with the sword but is drawn with a lance. No body carries an axe, and no unit is added for one.


## Next
Waiting on the owner's look sheet drive-calls/2026-12-21a-chop-thrust (spear reading, sword, guards, horsemen, flashes, guard feel, soldiers' guards, first person)

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Poses by blow kind (criterion 1): content/render/poses.json gives the sword rig chop and thrust, the spear rig overarm and underarm, and the lance rig (the horseman, whose rules weapon is the sword) chop and thrust, each a wind-up and a strike, and every rig a high and a low guard. The axe is left unposed: no body carries one. Load refuses a kind or aim the melee lacks, a kind or aim twice, and a unit drawn by a rig that does not strike its weapon's blows. `mise run check` passes: `test_poses_load_against_the_bodies_and_the_melee`, `test_a_blow_raises_strikes_as_it_lands_and_recovers` (not struck a tick before the landing tick of a 300 ms wind-up, struck on it), `test_bad_poses_are_refused`, `test_shipped_units_are_drawn_striking_their_weapons_blows`.
- Guards (criterion 2): the shield is its own limb, carried by the off arm at the hand, and turned back so its face stays toward the front. From the rigs' turns: sword and spear high guard shield centre (0.12, 1.79, 0.41) with its face 12° off the front, low guard (0.20, 0.91, 0.35) 8° off. Lance: high (0.18, 1.81, 0.37) 12°, low (0.26, 1.04, 0.47) 8°. s-blow-poses had high (0.13, 1.85, 0.29) with the face ~100° off, like a roof, and low (0.18, 0.90, 0.58) 34° off.
- Telegraph gone (criterion 3): client/telegraph.pmr and content/render/telegraph.json are deleted, and so are the blow bars and guard plates in client/served.pmr. `git grep -i telegraph` finds only the net melee bench's wire model and a sim comment. The selection plates are kept. The result flashes stay, as they were: the verdict bar on the avatar's own blow, at its aim's height in hit/blocked/missed colours, and the mark over the avatar of what a blow at it did. They now come from client/results.pmr and content/render/results.json, with telegraph.json's values. Fighter.wound, which only the own blow's bar used, is removed.
- Review round's look fixes (poses.json). Tip positions are from the rigs' turns, in the body's frame (a rider's is 0.6 m above the horse's):
  - Spear overarm strike: lands 12° below level, tip at (z 2.30, y 1.43), chest-to-face of a standing enemy. It was 25° down at y 1.02.
  - Lance chop: the wind-up is 5° down, so its shaft runs above the horse's head. The strike lands at y 0.85 (1.45 m above the ground) at z 2.80. It was y 0.35, near the ground.
  - Lance thrust: the wind-up is drawn back with the point 12° up, so the raise and the wind-up pass over the horse's head and neck. The strike is unchanged, landing at a footman's chest. Its shaft runs 0.36 m to the right of the horse's centre line, which is 0.2 m clear of the head's side; from the right side it still crosses the head in profile, as any lance aimed ahead would.
- Shots (criterion 4), under /scratch/agent2/horse-and-sword/U-Q6AX66LLKDCSMZH7/shots/:
  - close_sword.png, close_spear.png and close_lance.png: each of the rig's blow kinds from the front and the side (rest, half raise, wound up, landing, recovery), then both guards from the front and the shield side. They are taken from the pose_sheet scenario (content/render/scenarios/pose_sheet.json, whose army fights in the coop battle's melee) with `client-release --scenario pose_sheet --shots <dir> --shot-every 2 --relief-scale 0 --width 900 --height 1000 --detail full`, and composed by tools/grid.py.
  - follow_melee_0-4s.png, follow_melee_4-10s.png and follow_melee_6.0s_full.png: render_gate_melee from the follow camera, `--shots <dir> --shot-every 0.1 --width 1280 --height 720`.
- Render gate on gpc21 at cdefb5a, after the review round and with main's CameraSlow fix (732aba0) merged (criterion 4). Every served run now measures. The runner waits for a quiet host before each bench: GPU 0-8 %, load1 1.6-1.9 at the start. The two reruns are marked "+dirty" only because the records (this file and gate.jsonl) were uncommitted. Logs are in /scratch/agent2/horse-and-sword/U-Q6AX66LLKDCSMZH7/runs/gate3-5.log, and bench/results/gate.jsonl records every run.
  - render-tiered: within. Frame p50 0.98 ms, p99 2.23 ms.
  - render-gate: first run voided as noisy (p50 varies 0.172; p50 1.30, p99 4.12, host sim p99 5.06 ms). Rerun within: frame p50 0.88 ms, p99 2.15 ms; host sim p99 3.43 ms, encode p50/p99 0.49/0.83 ms; client decode p99 0.37 ms.
  - render-gate-follow: first run timed out, since the host was not quiet for 1800 s (another user's load at 12). Rerun voided as noisy (p50 varies 0.155): frame p50 1.34 ms, p99 4.39 ms; host sim p99 3.21 ms; encode p50/p99 0.59/0.99 ms; decode p99 0.48 ms. s-blow-poses' was voided noisy the same way (B-2LJRAY4TEP5LX45A).
  - render-gate-full: within. Frame p50 2.27 ms, p99 4.73 ms; host sim p99 3.13 ms; encode p50/p99 0.49/0.88 ms; decode p99 0.37 ms.
  - render-gate-crush: within. Frame p50 1.63 ms, p99 3.06 ms; host sim p99 3.13 ms; encode p50/p99 0.49/0.73 ms; decode p99 0.34 ms.
- The sim is untouched. At cdefb5a, after the review round, `mise run net:hash` gives 0xc47beb1dadc456c0 at tick 1200, and 1 and 4 threads agree. `mise run save:resume` passes: saved at tick 2415, 300 of 300 ticks match the uninterrupted run, and the saves at tick 2715 are the same 2145756 bytes. `mise run smoke` passes, and so does `mise run check` (its hook ran on every commit).
- Shots retaken at cdefb5a after the look fixes. In render_gate_melee the avatar strikes 8 blows (3 hit, 5 stopped) and takes 22 (7 stopped); the verdict bar and the struck mark show over it.
- Merged in main 7e0346a (with the owner's idle motion: idle only when not fighting; the off_arm rename carried onto main's blocks). On the merge: check (39+44), smoke, net:hash 0xc47beb1dadc456c0 at tick 1200 with 1 and 4 threads agreeing, save:resume 300/300 at 2145756 bytes; log gpc21:/scratch/agent2/horse-and-sword/U-Q6AX66LLKDCSMZH7/merge-main.log. Review fixes verified by an independent Opus reviewer.
- The owner judged the look on drive-calls/2026-12-21a-chop-thrust (2026-12-21): spear reading as built (up overarm, level or down underarm); sword chop and thrust kept, with a note that a chopping blade must turn on its long axis so the edge leads (B- below); guards kept ('real combat will show us what we need to tweak, but for now it looks good'); result flashes stay until bodies react to hits and sound exists, then go.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: amend D-7CAS6HOYCL2TESCZ. A rig's blows are keyed by the melee's blow kinds and its guards by its aims, so a body strikes what its unit's weapon offers at an aim. The client maps a blow's aim to its kind through the roster unit's weapon, so the wire and the sim are unchanged. The timing stays: the raise over the first 60 % of the wind-up, the strike over the last 40 % landing on the blow's tick, 300 ms of recovery.
- [x] decision: the shield is a limb of its own, carried at the hand by the off arm, whose sleeve is the "off_arm" limb in bodies.json. A guard raises the arm and turns the shield back, so its face stays within 20° of the front.
- [x] decision: the telegraph's blow bars and guard plates are gone, so blows and guards read from the bodies alone. The hit/blocked/missed result flashes over the avatar stay, in their own results.json; the owner's sheet asks whether to replace them later.
- [x] backlog: the horseman's rules weapon is the sword, but it is drawn with a lance, so the lance rig chops and thrusts. Give the horseman a lance weapon in melee.json, or draw it with a sword.
- [x] backlog: the axe has no pose because no body carries one. An axeman body would pose its chop.
- [x] backlog: B-WCFVO3F2RVRYJ6GW stays open in a new form. With the guard plate gone, a player in first person cannot see the guard they hold, nor their own blow, since both are on the body below the eyes. The result flashes stand over the head, also out of view.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 blows posed by kind and guards by aim, the shield on an off arm, the telegraph removed
- 2026-12-20 pose sheet and follow-camera shots taken; render gate run on gpc21, its served runs blocked by CameraSlow from 6cbc7a3
- 2026-12-20 review round: result flashes restored in results.json, posing pays only for moved limbs, army fights checked at scenario load, spear overarm and lance strikes landed at chest height
- 2026-12-21 render gate rerun at cdefb5a with main's CameraSlow fix: tiered, gate, full and crush within; follow voided noisy
- 2026-12-21 phase execute → finalize
- 2026-12-21 owner's look sheet answered and applied; harvested: D-LNZ4VMVM7D3GNOV5 (supersedes D-7CAS6HOYCL2TESCZ), D-HOOPSH2WKQNBULBC, D-F5DKX2I3LIIYXQX3, B-XZOR64LJ37IJDHAD (horseman lance), the axeman body, B-WCFVO3F2RVRYJ6GW noted (first-person arms)
