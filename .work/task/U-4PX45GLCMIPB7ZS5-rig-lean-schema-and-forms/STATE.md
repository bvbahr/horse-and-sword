---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - core/shapes/poses.pmr loads optional leans {limb, from_deg, to_deg} (including like/without inheritance, finite_yaw, lean_share, and pose_shift_most), rejecting missing/unknown fields, non-root limbs, invalid degree bounds (from_deg < 0, to_deg > 180, to_deg <= from_deg), unmounted/dual-use/unused/mount-slot-0 bodies, or without dropping an inherited lean limb with reader::Invalid; dev/fit_arms compiles cleanly and preserves/checks leans parity including materialize_like_rig allowlist and NaN-safe angle comparison
  - core/battle/forms.pmr#part_of classifies IdlePart.Head as Part.Head before checking limb == "trunk", with zero client/ or content/ edits and bit-identical net:hash and baseline-vs-branch forms.pmr digest on shipped content
  - Unit and proof tests in core/shapes/poses_test.pmr, core/battle/forms_test.pmr, and dev/fit_arms/*_test.pmr verify all invalid leans rejections, lean_share <= 1e-5, finite_yaw NaN/±Inf normalization, Head-on-trunk Part.Head baking, deterministic baseline-vs-branch forms digest parity, and fit_arms leans round-trip/override/NaN parity; mise run check, cross-OS pomar check --deny-warnings, check:static, reuse lint, dp check, mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-schema-and-forms

## Purpose
Add pure `core/` and `dev/fit_arms/` support for mounted rig leaning (`leans`, `finite_yaw`, `lean_share`, `pose_shift_most`) and fix `core/battle/forms.pmr#part_of` so `IdlePart.Head` blocks mounted on `trunk` bake as `Part.Head`, with zero `client/` or `content/` edits.

## Scope
In: `core/shapes/poses.pmr`, `core/shapes/poses_test.pmr`, `core/battle/forms.pmr`, `core/battle/forms_test.pmr`, and `dev/fit_arms/{emit,check}.pmr` + `dev/fit_arms/*_test.pmr`.
Out: Client `trunk_yaw` / lean runtime posing (split cleanly to sibling `U-J7OXDCCCCLESUOEM` `task/rig-lean-client-posing`); any edits under `client/` or `content/`.

## Context & constraints
- Split under `Reviews end` after `astra` Verification Pass 1 confirmed Criteria 1 & 2 (`core/` + `dev/fit_arms/`) PASS with 0 findings while raising N1/N2 in `client/glide.pmr` and `client/pose_test.pmr`.
- Design and measurement report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` (§2.1–§2.5, §3.1, §3.3 Task A).
- Cornerstone `D-IXVTAKKSGLMVXCRF`: code holds mechanisms, content holds values; zero `content/` edits and bit-identical `net:hash` / `forms.pmr` digest on shipped content.

## Next

## Evidence
- Commit `0aa8f8ec` on `rig-lean-schema-and-forms` (11 files under `core/` and `dev/fit_arms/`, zero `client/`/`content/`/`.work/` diff), merged `--no-ff` onto `main` at `298df0cf`.
- `astra` Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.rig-lean-schema-and-forms-review.01MB1X2XJHYCBA238QP06SXEDT.10.md`): **APPROVE — 0 High, 0 Medium, 0 Low** across all 3 criteria (`net-hash-parity.log` confirmed `68ae0622 == 0aa8f8ec` across ticks 900/1800/3600 and AI hashes on 1t and 4t; `proofs.log` confirmed shipped `forms.pmr` digest `content=0x346404c55d5aefe3` / `baked=0x66983bf2e2d9c049`, `lean_share` `max_err = 0.0`, `dev/fit_arms` 101/101).
- Post-merge gates on `298df0cf` (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/rig-lean-part1-merge-gates.log`): cross-OS `pomar check . --os linux|macos|windows --deny-warnings` PASS, `dp check` + `reuse lint --quiet` PASS, `mise run check` PASS (`285.79 s`), `mise run net:hash` PASS (`1t == 4t == 0x34a5b8fbf1cdd8de`, ai `0x6e834ee0324c23ea`, bit-identical to `main`), `mise run save:resume` PASS (`4/4` byte-identical in `30.25 s`).

## Harvest
- [x] learning: `dev/fit_arms/emit.pmr#materialize_like_rig` keeps an explicit key allowlist that must stay in sync with `core/shapes/poses.pmr` rig keys (`leans`) -> L-2UTVHLHDTO5QWP6G
