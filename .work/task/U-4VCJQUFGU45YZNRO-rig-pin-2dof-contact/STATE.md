---
phase: finalize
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
Finalizing and closing after landing `rig-pin-2dof-contact` on `origin/main` as `be2d0df3`.

## Evidence
- Landed on `origin/main` via `mise run land rig-pin-2dof-contact` at `be2d0df3` (branch commits `c9e47bc2` R1, `5d85b5a0` Fix Round 1, merged with `origin/main` at `f54c1d60`). Zero `content/` edits.
- Independent `astra` (`openai-codex/gpt-6.3-astra`) Verification Pass 1 (`%291`, closed) returned `VERDICT: APPROVE` (`0H/0M/0L`; Round 1 High on `rig.leans == none` `pin_rotates_yaw` gating RESOLVED).
- Stamped pre-land verification on `f54c1d60`: `mise run check` PASS (`check: f54c1d60 passed, and may go to main`, 891/891 Pomar tests + 37/37 Python tests), path-first cross-OS `pomar check . --os linux/macos/windows --deny-warnings` PASS, `pomar fmt --check .` PASS, `toolchain/check-line-starts.sh` PASS, `reuse lint --lines` PASS, `dp check` PASS; stamped `gates-fix1.log` confirmed bit-identical `net:hash` (`0x34a5b8fbf1cdd8de`) and `save:resume` (4/4 PASS).
- Measured 1-to-1 full-lean parity (`proofs-fix1.log`, 76/76 PASS): `client/pose_test.pmr` Fixture 1 (no `leans`, `0°/+50°/-50°`) max error `0.002146 mm` (pin `0.001354 mm`), Fixture 2 (`leans` + `pin`, `0°/+50°/-50°`) max error `<= 0.001922 mm` across ALL blocks with zero skipped blocks; `forms_test.pmr` 235-pose × 5,137-yaw sweeps for both no-`leans` and with-`leans` rigs (0 bound violations); `contact_test.pmr` 800 rotating + 200 non-rotating trials (0 fast-vs-exact mismatches, 0 bound violations).

## Harvest
- [x] learning: Mounted `Rig.pin` 2-DOF contact `pin_rotates_yaw` mirrors `apply_lean` gating, `sqrt(2)` XZ reach bounds, and `stills -> moveds -> pins` tie-break parity (`L-UJFFQI3NRMDSAH6M`).
