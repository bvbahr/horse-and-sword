---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/pose.pmr invokes poses::solve_pin after idle transforms for rigs with pin across active combat, full idle, partial fight-to-idle transitions, gait, Shield-tagged blocks, and rearing (with precomputed pin_parent_idle, grip-relative f64 3x3 inverse_compose_moved guarded against f32 overflow plus exact fast local path at idled <= 0.0, pinned gait/idle suppression across all placement loops, sound reach_of culling, and <= 0.1 mm same-origin agreement with core/battle/forms.pmr)
  - client/pose_test.pmr proves same-origin client-vs-forms agreement (<= 0.1 mm), glide continuity across active/partial/full idle, Shield-tagged and untagged full/partial idle, active gait + 20-deg swing suppression across all modes, simultaneous rearing + idle, wide-field 50 m / 100 km parity, and death continuity; zero core/, dev/, or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume 4/4 all pass
---

# task/rig-pin-client-pose

## Purpose
Wire `poses::solve_pin` into `client/pose.pmr` across combat, full idle, partial fight-to-idle transitions, gait, `Shield`-tagged blocks, and rearing once `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) lands on `main`, unblocking `U-FBXKSOR4MSQDLKQC` (`task/mounted-bearer-sword`) Fix Round 1.

## Scope
In: `client/pose.pmr` and `client/pose_test.pmr` only.
Out: `core/`, `dev/`, `content/`, and `client/{battle_view,served,observer}.pmr`.

## Context & constraints
- Split cleanly from `U-PG3WL4UI22ZU2L7N` under `Reviews end` after `astra` Verification Pass 1 (`5431ed60`, preserved read-only on branch `rig-limb-pin`) confirmed all `client/pose.pmr` and `client/pose_test.pmr` changes (H1 post-idle `solve_pin`, `pin_parent_idle`, grip-relative `f64` 3×3 `inverse_compose_moved` with `fits_f32` guard, fast local path at `idled <= 0.0`, pinned gait/idle suppression, `reach_of` bounds, wide-field parity, idle/partial/gait/rearing proofs) RESOLVED with `0H/0M/0L`.
- Waits strictly for `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) to land on `origin/main`, then lands cleanly in one round and deletes reference branch `rig-limb-pin` (`5431ed60`).


## Next

## Evidence
- Merged to `origin/main` as `02625bf7` (`768e8da4` Round 1 + `3f2c69a3` Fix Round 1 + `ac331a20` merge with `origin/main`), passing independent `astra` Verification Pass 1 (`APPROVE`, `0H/0M/0L`).
- Targeted `--release --deny-warnings` proofs (`proofs-fix1.log`): `client/pose_test.pmr` 35/35, `client/glide_test.pmr` 11/11, `core/shapes/poses_test.pmr` 7/7, `core/battle/forms_test.pmr` 12/12; Fixture 1 same-origin worst `0.002146 mm <= 0.1 mm`, Fixture 2 sweep/rearing/death/glide/gait+swing/H1 shield+untagged attachments `<= 0.000983 mm <= 0.1 mm`; `100 km` wide-field rotation parity `0.0 deg <= 1e-4 deg` across mounted active, full idle, partial idle, rearing+partial idle, unmounted footman, and sub-ULP (`< 7.8125 mm`) parent displacements (counterfactual pre-fix drift `0.813–1.701 deg > 0.1 deg`).
- Full pre-land gates (`gates-fix1.log` + merged `ac331a20`): `mise run check`, cross-OS `pomar check --deny-warnings` (`linux`/`macos`/`windows`), `fmt`, `check-line-starts`, `reuse lint --lines`, `dp check`, bit-identical `net:hash` (`0x34a5b8fbf1cdd8de` on 1t and 4t), and `save:resume` (`4/4` matching 300/300 ticks and save bytes).

## Harvest
- [x] learning: `L-2HJFWTKKJ7S5XTJE` — keep `pose_standing` frames anchor-local (`anchor = Vec3(agent.x, ground_y, agent.z)`) through idle, saddle carry, blending, and post-idle IK, adding `anchor` once in `place`/`place_moved` to preserve `0.0 deg` 100 km rotation parity.
