---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - LIMBS_MOST is raised to 10 across client posing and gliding with room for hips, trunk, cape, two bent arms, weapons/shields, and extras
  - Each arm is counted independently under a shared trunk/chest in client/poses.pmr#arm_of and mark_arms so moving one arm under a chest no longer stills the other arm or trunk
  - Every rig that parries explicitly names its parry limb in content/render/poses.json (validated as carrying the weapon, remapped across like/without, and forbidding yaw_deg > 0 on a branching trunk/chest limb or ancestor), and met_by_weapon handles a non-root parry limb carried by a turned parent frame
  - Zero change of look across all shipped rigs, blows, guards, and parries; automated poses/pose/glide tests, cross-OS pomar check, and all mise gates pass
---

# task/body-turns-groundwork

## Purpose
Implement Step 1 of `slice/s-body-turns` (`DESIGN.md`): raise `LIMBS_MOST` to 10, count each arm independently under a shared trunk/chest in `arm_of`/`mark_arms`, name the parry limb explicitly in content (forbidding chest yaw parries and supporting non-root parry limbs in `met_by_weapon`), with zero change of look on all shipped rigs.

## Scope
In:
- `client/poses.pmr`, `client/poses_test.pmr`: raise `LIMBS_MOST = 10`; stop `arm_of` at a limb whose parent carries multiple limbs so sibling arms under a trunk/chest do not still each other (`B-4IFO4I2FYWNAX6N3`); require explicit `"limb"` on `"parry"` (validated as carrying `rig.weapon`, remapped across `like`/`without`, forbidding `yaw_deg > 0` on any branching trunk/chest limb or ancestor).
- `client/pose.pmr`, `client/pose_test.pmr`, `client/glide.pmr`, `client/glide_test.pmr`: carry `Parry` (`limb`, `most`) and update `met_by_weapon` so a non-root `parry.limb` (`parent >= 0`) transforms striker and body-center coordinates through the parent limb frame (`parent_world` / `parent_body`).
- `content/render/poses.json`: add `"limb"` to each existing `"parry"` block (`"arm"` for `lance`, `bare_sword`, `bearer_lance`; `"trunk"` with `"yaw_deg": 0.0` for `both_hands`) with zero change to any pose, guard, or parry trajectory.
Out: Turning-body pose content (Steps 4–7), offline arm-fitting tool (Step 2), `bodies.json` / `corpses.json` cape naming (Step 4), `core/*`, `dev/smoke*`, `mise-tasks/*`, or `.work/`.

## Context & constraints
- Unblocked M2 critical path (`PLAN.md` Step `5k`), Step 1 of `.work/slice/U-L5JVO24JSLOH7FUS-s-body-turns/DESIGN.md`, directly following closure of `slice/s-four-aims` (`7faed0e2`).
- Must honor `D-KL6F76ZSPTU6PUUV`, `D-Z6PUCEQYA7RIR7YO`, `D-2SOAG5C5F64A75TA`, and `L-5REH3S6WUC66HPSC`.
- Landing Step 1 first finalizes the `poses.json` schema (`LIMBS_MOST = 10`, explicit `parry.limb`) before `slice/s-contact-shapes` extracts the shared pure shape-schema reader.


## Next
Launch Slot 1 coder worker in worktree `/scratch/agent1/horse-and-sword/body-turns-groundwork` to ship Step 1 groundwork with zero change of look and full unit/pose/glide test coverage.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
