---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - content/battle/units.json equips horseman.bearer with arming_sword; content/render/bodies.json updates rider_standard LOD0/LOD1/LOD2 from lance to arming_sword (including a simplified sword at LOD2) with trunk, off_arm, and off_forearm limb tags, lies_as head/cape/off_arm/off_forearm/standard tags, outward-nudged saddle pole fixed in horse space with <= 65.5 cm off-arm stretch, and preserved 5.15 m / 2.9 x 1.9 LOD1/LOD2 banner dimensions; content/render/poses.json replaces bearer_lance with bearer_horse_sword declaring leans [25, 50] deg and pin (off_arm, off_forearm, hand_m); content/render/corpses.json and content/render/idle.json match the sword rig
  - core/battle/reach.pmr#check_weapon_reaches passes all 67 shipped blow paths with all 4 horse_standard sword blows in [1.55, 1.75] m; client/pose_test.pmr passes horse_standard weapon parry >= 70/75 on both slashes, client-vs-forms <= 5.0 mm same-origin agreement, <= 2.5% swept contact disagreement, <= 5.0 cm weapon-in-motion gap, LOD1 and LOD2 weapon-presence assertions, explicit all-8-fall/sprawl corpse outward/ground-height/clearance proof, and an explicit 25-yaw (-60..+60 deg, step 5 deg) zero-penetration clearance and rendered shoulder/elbow/hand-to-pole attachment (<= 1.0 mm) proof across all 4 blows and 4 guards while retaining the fixed saddle pole
  - All affected fixtures and test suites (client/{poses,pose}_test.pmr, core/battle/{forms,reach,contact}_test.pmr, core/shapes/units_test.pmr, core/net/testdata/sideways/render/poses.json, dev/fit_arms/ fixtures and tests) are updated; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, and mise run save:resume all pass
  - 'Owner visual gate: rendered review clips and stills (mounted bearer sword blows at side arcs -60/-45/+45/+60 deg, dead-ahead 0 deg, rearing, guards/parries, and corpse) are published on an independently reviewed dert sheet under drive-calls/ and approved by the owner before merging to main'
---

# task/mounted-bearer-sword

## Purpose
Equip the mounted standard bearer (horse_standard / rider_standard) with a one-handed arming_sword and the leaning bearer_horse_sword rig, update affected fixtures and tests, and produce owner review clips and stills for visual sign-off.

## Scope
In: `content/battle/units.json`, `content/render/{bodies,poses,corpses,idle}.json`, `client/{poses,pose}_test.pmr`, `core/battle/{forms,reach,contact}_test.pmr`, `core/shapes/units_test.pmr`, `core/net/testdata/sideways/render/poses.json`, `dev/fit_arms/` fixtures/tests, plus owner review media rendered into scratch/drive-calls.
Out: `core/battle/{sim,melee,strikes,world,runner,session}.pmr` (no combat rule changes), `client/{battle_view,served,observer}.pmr` (Slot 1), `Rig.pin` 2-bone IK mechanism (lands first in prerequisites `U-PG3WL4UI22ZU2L7N` `task/rig-pin-core-ik` and `U-PZ6DURQNNM7BT3CU` `task/rig-pin-client-pose`), remote mounted `trunk_yaw` wire replication (separate follow-up if owner wants Option 3), merging to `main` prior to owner visual approval on a `drive-calls/` `dert` sheet.

## Context & constraints
- Step 8 Task B of `slice/s-weapon-lengths` (`U-YSXROH2DZUKYP4PQ`); Task A (`leans` schema, `trunk_yaw` view/pose/glide/served/observer plumbing, `forms.pmr` head-on-trunk fix) and `U-D6JK4RE7QGT5V6NY` (2-DOF mounted contact frames & same-origin `pose_test.pmr` proofs) are both live on `main`.
- `astra` Round 1 (`%260`, idle for Verification Pass 1) returned `CHANGES_REQUESTED` (`0H/3M/0L`) on `bfbb6bec`: (M1) LOD2 dropped the lance without adding a simplified sword; (M2) unparented `off_arm`/`off_forearm` detached up to 50.0 cm from the rotated/leaned `trunk` left shoulder while keeping the pole fixed; (M3) corpse test checked only blade Y-axis tilt instead of all 8 fall/sprawl outward/ground-height/clearance bounds. Prerequisites `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) and `U-PZ6DURQNNM7BT3CU` (`task/rig-pin-client-pose`) land declarative 2-bone IK pinning on `main` first so Fix Round 1 stays strictly within content/fixtures/tests/media.
- Verified geometry & rig design: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` and `candidate_rig.json` (do NOT apply stale Dec-25 `rider-sword.patch`).
- `rider_standard` LOD1/LOD2 MUST preserve `main`'s `5.15 m` pole and `2.9 x 1.9` banner cloth dimensions (`L-VXVBWVJJ3QIYXZGQ`).
- `core/net/testdata/sideways/render/bodies.json` symlinks live `content/render/bodies.json`, so `sideways/render/poses.json` must stay synchronized with `rider_standard`'s `trunk`/`off_arm`/`off_forearm` limb tags and `pin`.
- Owner-only gate (`AGENTS.md`): art direction, look, and feel require owner approval on an independently reviewed `dert` sheet under `drive-calls/` before merging.


## Next
Unblocked: prerequisite `U-4VCJQUFGU45YZNRO` (`task/rig-pin-2dof-contact`) landed on `origin/main` as `be2d0df3`. Merge `origin/main` into `/scratch/agent1/horse-and-sword/mounted-bearer-sword`, remove the `client/pose_test.pmr` pinned-limb skip so all 44/44 blocks pass full-lean `<= 5.0 mm` same-origin parity via `table.pin_pose_at`, check if `core/save/host_test.pmr`'s 768 MB bump can be reverted cleanly, tighten M2 (add `obb_penetration <= 0.0` checks across full idle, partial-idle blend, and rearing) and M3 (tighten corpse blade and off-arm `min_y <= 0.05 m` ground-contact bounds across Parts A/B/C), run fresh `astra` code review, and on `APPROVE` publish the `astra`-endorsed owner visual `dert` sheet under `drive-calls/` before merging.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
