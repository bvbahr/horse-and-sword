---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - core/battle/forms.pmr and core/battle/contact.pmr resolve mounted Rig.pin limbs dynamically in horse space at the struck rider's live 2-DOF relative yaw (cos_rel, sin_rel) using trig-free f64 arithmetic and shape_poses::solve_pin, with provably sound analytical yaw-invariant pin_core_m/pin_arm_m/core_m broad-phase bounds and zero per-contact heap allocation
  - core/battle/forms_test.pmr, core/battle/contact_test.pmr, and client/pose_test.pmr prove exact 1-to-1 full-lean drawn-vs-rules parity across ALL blocks (including pinned upper/lower limbs, zero skipped blocks, <= 5 mm bound), bit-identical fast-vs-exact contact::touch and overlaps_start across arbitrary mounted trunk yaws including +/-50..60 deg, and zero missed hits; zero content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/rig-pin-2dof-contact

## Purpose
Resolve mounted `Rig.pin` contact solids dynamically in horse space at the struck rider's live 2-DOF relative yaw `(cos_rel, sin_rel)` in `core/battle/forms.pmr` and `core/battle/contact.pmr`, eliminating the ~45 cm drawn-vs-hitbox mismatch at full lean (`±50°`..`±60°`) under `D-ENMXGY6ZVKDLQPSP` before `task/mounted-bearer-sword` finishes.

## Scope
In: `core/battle/forms.pmr`, `core/battle/contact.pmr`, `core/battle/reach.pmr` (if needed for pinned `Trunk`/`Head` completeness), `core/battle/forms_test.pmr`, `core/battle/contact_test.pmr`, `core/battle/reach_test.pmr` (synthetic `Form` literal fields only if required), and `client/pose_test.pmr` (synthetic `Rig.pin` full-lean 1-to-1 same-origin parity across ALL blocks with zero skipped blocks).
Out: `content/`, `client/pose.pmr`, `core/battle/{sim,melee,strikes,world,runner,session}.pmr`, `client/served.pmr`, `U-FBXKSOR4MSQDLKQC` (`task/mounted-bearer-sword`, resumes once this lands).

## Context & constraints
- Surfaced by `astra` Verification Pass 1 (`%260`) on `U-FBXKSOR4MSQDLKQC` (`348630a0`): `core/battle/forms.pmr#frames_of` previously solved `Rig.pin` once at `trunk_yaw = 0` and baked pinned limbs as rider-frame `moveds`, while `client/pose.pmr` anchors `pin.hand` in horse space (`grip_frame`) as the trunk rotates by `trunk_yaw`. At `50°` yaw, the pinned `Part.Arm` contact solids diverged by ~45 cm from the drawn arm.
- Must use strictly trig-free `f64` arithmetic + `shape_poses::solve_pin` (zero `sin`/`cos`/`atan2` in `core/battle/forms.pmr` and `core/battle/contact.pmr`, keeping cross-OS bit-determinism).
- Must account for any new `Forms` arrays (`pin_blocks`, `pin_parents`) in `bake_bytes_needed` (`L-3CQYTIGH7DLIUSIV`, `L-PYHS3RO4WOLFFFI2`) and compute provably sound analytical yaw-invariant `pin_core_m` / `pin_arm_m` / `core_m` broad-phase bounds (`L-SAG26UYNULBIZRSI`), with zero per-contact heap allocation (stack buffer) and broad-phase gating before invoking `solve_pin`.
- Unmounted pinned rigs (`not form.mounted`) have `horse_face == rider_face` always (`trunk_yaw == 0`) and keep their existing baked `moveds` path unchanged.
- Zero `content/` edits; `net:hash` stays bit-identical (`0x34a5b8fbf1cdd8de`).

## Next
Create fresh worktree `/scratch/agent1/horse-and-sword/rig-pin-2dof-contact` off `origin/main`, implement 2-DOF mounted `Rig.pin` resolution in `core/battle/{forms,contact}.pmr` + exhaustive parity/broad-phase tests, pass independent `astra` review, and land via `mise run land` to unblock `U-FBXKSOR4MSQDLKQC`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
