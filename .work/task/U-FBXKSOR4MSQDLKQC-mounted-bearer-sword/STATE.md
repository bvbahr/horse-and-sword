---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - content/battle/units.json equips horseman.bearer with arming_sword; content/render/bodies.json updates rider_standard LOD0/LOD1/LOD2 from lance to arming_sword with trunk limb tags, lies_as head/cape tags, outward-nudged saddle pole with <= 65.5 cm off-arm stretch, and preserved 5.15 m / 2.9 x 1.9 LOD1/LOD2 banner dimensions; content/render/poses.json replaces bearer_lance with bearer_horse_sword declaring leans [25, 50] deg; content/render/corpses.json and content/render/idle.json match the sword rig
  - core/battle/reach.pmr#check_weapon_reaches passes all 67 shipped blow paths with all 4 horse_standard sword blows in [1.55, 1.75] m; client/pose_test.pmr passes horse_standard weapon parry >= 70/75 on both slashes, client-vs-forms <= 5.0 mm same-origin agreement, <= 2.5% swept contact disagreement, <= 5.0 cm weapon-in-motion gap, corpse flat-ground lie, and an explicit 25-yaw (-60..+60 deg, step 5 deg) zero-penetration clearance assertion against horse neck/head/barrel and banner pole/cloth across all 4 blows and 4 guards
  - All affected fixtures and test suites (client/{poses,pose}_test.pmr, core/battle/{forms,reach,contact}_test.pmr, core/shapes/units_test.pmr, core/net/testdata/sideways/render/poses.json, dev/fit_arms/ fixtures and tests) are updated; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, and mise run save:resume all pass
  - 'Owner visual gate: rendered review clips and stills (mounted bearer sword blows at side arcs -60/-45/+45/+60 deg, dead-ahead 0 deg, rearing, guards/parries, and corpse) are published on an independently reviewed dert sheet under drive-calls/ and approved by the owner before merging to main'
---

# task/mounted-bearer-sword

## Purpose
Equip the mounted standard bearer (horse_standard / rider_standard) with a one-handed arming_sword and the leaning bearer_horse_sword rig, update affected fixtures and tests, and produce owner review clips and stills for visual sign-off.

## Scope
In: `content/battle/units.json`, `content/render/{bodies,poses,corpses,idle}.json`, `client/{poses,pose}_test.pmr`, `core/battle/{forms,reach,contact}_test.pmr`, `core/shapes/units_test.pmr`, `core/net/testdata/sideways/render/poses.json`, `dev/fit_arms/` fixtures/tests, plus owner review media rendered into scratch/drive-calls.
Out: `core/battle/{sim,melee,strikes,world,runner,session}.pmr` (no combat rule changes), `client/{battle_view,served,observer}.pmr` (Slot 1), remote mounted `trunk_yaw` wire replication (separate follow-up if owner wants Option 3), merging to `main` prior to owner visual approval on a `drive-calls/` `dert` sheet.

## Context & constraints
- Step 8 Task B of `slice/s-weapon-lengths` (`U-YSXROH2DZUKYP4PQ`); Task A (`leans` schema, `trunk_yaw` view/pose/glide/served/observer plumbing, `forms.pmr` head-on-trunk fix) and `U-D6JK4RE7QGT5V6NY` (2-DOF mounted contact frames & same-origin `pose_test.pmr` proofs) are both live on `main`.
- Verified geometry & rig design: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` and `candidate_rig.json` (do NOT apply stale Dec-25 `rider-sword.patch`).
- `rider_standard` LOD1/LOD2 MUST preserve `main`'s `5.15 m` pole and `2.9 x 1.9` banner cloth dimensions (`L-VXVBWVJJ3QIYXZGQ`).
- `core/net/testdata/sideways/render/bodies.json` symlinks live `content/render/bodies.json`, so `sideways/render/poses.json` must stay synchronized with `rider_standard`'s `trunk` limb tags.
- Owner-only gate (`AGENTS.md`): art direction, look, and feel require owner approval on an independently reviewed `dert` sheet under `drive-calls/` before merging.


## Next
Implement `mounted-bearer-sword` content, fixtures, tests, and owner review media in worktree `/scratch/agent1/horse-and-sword/mounted-bearer-sword`, run independent `astra` review, then hold on an `astra`-endorsed `dert` sheet under `drive-calls/` for owner visual sign-off.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
