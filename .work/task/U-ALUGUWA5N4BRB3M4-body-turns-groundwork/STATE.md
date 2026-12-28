---
phase: finalize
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
Finalized and verified on `main` (`a82c3bf8`); ready to close.

## Evidence
- Branch commits `08262ebd` and `79be010c` merged `--no-ff` onto `main` (`a82c3bf8`, `+1244/-99` across 9 files: `client/{glide,glide_test,parry,parry_test,pose,pose_test,poses,poses_test}.pmr`, `content/render/poses.json`).
- Independent `astra` review (`horse-and-sword.body-turns-groundwork-review`): Round 1 caught 1 High (`without` dropping an inherited per-aim guard limb remapping to `-1`) and 1 Medium (`off_upright` projecting onto parent XZ rather than the transformed body upright axis under a tilted parent); Fix Round 1 (`79be010c`) resolved both with regression tests; Verification Pass 1 returned `APPROVE` (0 High, 0 Medium, 0 Low).
- Post-merge verification on `main` (`a82c3bf8`): cross-OS `pomar check` (`linux`/`macos`/`windows`) and `./toolchain/check-line-starts.sh` exit 0; `mise run check` exit 0 (`129.42s`, `check:records` `ok`, `core` `342/0`, `client` `261/0`, `server` `2/0`, `dev` `3/0`, `bench/*` `9/0`, total `617/0`); `mise run check:traps` `342/0`; `mise run net:hash` (`13.11s`, 1T==4T agree); `mise run save:resume` (`26.44s`, 4/4 match); `mise run smoke` (`325.59s`, all scenarios + `smoke-resume` passed). Zero change of look across all shipped rigs.

## Harvest
- [x] learning: parent-frame parry body-clearance upright transform and `like`+`without` dropped-guard/parry tracking (`L-ZYXE7VKDL2AMKPT2`)
- [x] backlog: updated `B-4IFO4I2FYWNAX6N3` noting shared-trunk independent-arm stilling (`client/poses.pmr#arm_of`) is resolved by `a82c3bf8`
