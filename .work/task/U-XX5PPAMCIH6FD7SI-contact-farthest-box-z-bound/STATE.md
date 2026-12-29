---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Add purely additive contact::NotABox and contact::farthest_box_z_bound in core/battle/contact.pmr (without modifying meets, crosses, follow, touch, or overlaps_start) providing a provably sound conservative upper bound on d >= 0 for oriented box solids (solid.disc == false) where contact::meets(edge, solid, 0.0, d, 0.0) != none following L-SAG26UYNULBIZRSI, and failing closed with NotABox when solid.disc == true
  - For every box solid and finite d >= 0 where meets(edge, solid, 0.0, d, 0.0) != none, farthest_box_z_bound returns some(ub) with finite ub >= d (including wide fields, near-parallel boxes, and MAX_F32 clamping), rejects negative raw dimensions and non-finite inputs across edge.{butt,tip,flat,thin,thick} and solid.{frame,half,round}, intersects constant m2k == 0 axes via exact Within.cut in (z, x, y) order (zero phantom hits on constant-axis near-misses), and stays tight within <= 0.1 mm on well-conditioned geometry
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass with zero content/ changes
---

# task/contact-farthest-box-z-bound

## Purpose
Add a provably sound, purely additive conservative upper bound `contact::farthest_box_z_bound` for oriented box solids (`solid.disc == false`) in `core/battle/contact.pmr` (following `L-SAG26UYNULBIZRSI`) so `core/battle/reach.pmr` (`U-GVAQZCA2ONG4AGXU`) can prove global overshoot exclusion (`d <= reach_m + 0.20 m`) against `Part.Trunk` and `Part.Head` solids (which `core/battle/forms.pmr` always constructs as boxes) without modifying runtime combat `meets`.

## Scope
In:
- `core/battle/contact.pmr` (purely additive, zero lines removed/changed in `meets`, `crosses`, `follow`, `touch`, `overlaps_start`): add `pub error NotABox` and `pub fn farthest_box_z_bound(edge: *forms::Shaft, solid: *forms::Solid) -> ?f32 | NotABox`, returning `NotABox()` immediately when `solid.disc` is true, rejecting non-finite or negative raw inputs across `edge.{butt,tip,flat,thin,thick}` and `solid.{frame,half,round}`, intersecting `d`-invariant (`m2k == 0.0`) axes using exact `Within.cut` in `(z, x, y)` order via shared `forms::into(frame, Vec3(dx, dy, 0.0))`, building affine IEEE 754 `f32` rounding envelopes (`SlabAxis.from_cut`) for `d`-varying (`m2k != 0.0`) axes, solving the resulting `<= 6`-plane 2D LP via interval-guarded Fourier-Motzkin elimination (`solve_lp_2d`), and clamping/rounding upward safely via `round_up_f32` / `MAX_F32`.
- `core/battle/contact_test.pmr`: purely additive unit and randomized soundness/tightness regressions for boxes (`NotABox` rejection on disc solids, `astra`'s constant-axis box near-miss `(1 + 2^-23, 0, 1) -> (2, 0, 1)` + positive companion, independent negative/non-finite `edge.thin`/`edge.thick`/`solid.half`/`solid.round` rejections, wide-field, near-parallel, `MAX_F32` overflow clamping, and randomized soundness + `<= 1e-4 m` tightness fuzz).
Out:
- Disc solids (`solid.disc == true`, only constructed for `Part.Shield` in `forms.pmr` and unused by `reach.pmr`) — deferred to backlog `B-YODHD32NCDTSDU3A`.
- `core/battle/reach.pmr` and `core/battle/reach_test.pmr` (sibling `U-GVAQZCA2ONG4AGXU` `task/drawn-reach-validator-module`).
- Modifying runtime combat predicates (`meets`, `crosses`, `follow`, `touch`, `overlaps_start`) or `content/`.

## Context & constraints
- Re-scoped from `task/contact-farthest-z-bound` (`d98853fc`) after `astra` Verification Pass 1 confirmed the entire box solver (exact constant-axis `Within.cut`, 2D LP with affine `f32` rounding envelopes, input validation, `MAX_F32` clamping) had 0 open findings while 1 High remained exclusively in the unused ~480-line disc solver (`core/battle/contact.pmr:1125-1135`). Because `core/battle/reach.pmr` queries only `Part.Trunk` and `Part.Head` and `core/battle/forms.pmr` only constructs `disc = true` for `Part.Shield`, narrowing `contact.pmr` to `farthest_box_z_bound` removes ~480 lines of dead geometry while satisfying 100% of `slice/s-weapon-lengths`'s needs.
- Reference commit `d98853fc` on branch `contact-farthest-z-bound` is preserved read-only until this unit merges.

## Next
Finalize and close `U-XX5PPAMCIH6FD7SI`, push `main`, remove `contact-farthest-box-z-bound` and `contact-farthest-z-bound` worktrees/branches, and dispatch sibling `U-GVAQZCA2ONG4AGXU` (`task/drawn-reach-validator-module`).

## Evidence
- **Commits:** `1477db9d` (purely additive `core/battle/contact.pmr` `339/0` lines + `core/battle/contact_test.pmr` `728/0` lines; zero deletions/changes in `meets`, `crosses`, `follow`, `touch`, `overlaps_start`, zero `content/` changes), merged `--no-ff` onto `main` at `ca4bd356`.
- **Independent review (`astra`):** Round 1 (`horse-and-sword.contact-farthest-box-z-bound-review.01MAZQVX7HD067D714REKVFRG6.7.md`) returned `Verdict: APPROVE` (0 High, 0 Medium, 2 non-blocking Low fuzz-test nits recorded on `B-YODHD32NCDTSDU3A`).
- **Post-merge verification on `ca4bd356`:**
  - `pomar test core/battle/contact_test.pmr -v --deny-warnings`: `14 passed, 0 failed`; 2,400-trial soundness & tightness fuzz recorded 0 violations, shipped `max_gap = 1.5735626e-05 m` (`<= 1e-4 m` bound), general `max_gap = 0.00010967255 m` (`<= 1e-3 m` bound).
  - Cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings`: exit 0 (`321`/`321`/`318` modules).
  - `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check`: exit 0.
  - `mise run check`: exit 0 (`203.46s`, all suites including `398` core, `274` client, `57` dev tests).
  - `mise run check:traps`: exit 0 (`398 passed, 0 failed`).
  - `mise run net:hash`: exit 0 (`21.16s`), 1t & 4t agree (`tick 3600: hash 0x556aa9448a79741c, ai 0x9b34fba64ea0ecc`, matching `main`).
  - `mise run save:resume`: exit 0 (`29.55s`, 300/300 ticks identical across all 4 scenarios).
  - `mise run smoke`: exit 0 (`306.64s`, `smoke-resume` passed).

## Harvest
- [x] learning: `L-E4S4C4LRUIFMNGTP` (Pomar `min`/`max` NaN swallowing and checked `f32(f64)` trap on finite values `> MAX_F32`)
- [x] learning: `L-NJCR3ADE2KWHCG3O` (reuse `forms::into` on `d`-invariant axes to preserve FMA contraction parity with runtime `contact::meets`)
- [x] backlog: noted `astra` Round 1's two Low box-fuzz test nits on `B-YODHD32NCDTSDU3A`
