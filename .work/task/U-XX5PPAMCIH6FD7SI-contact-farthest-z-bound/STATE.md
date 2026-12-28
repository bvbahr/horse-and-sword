---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Add purely additive contact::farthest_z_bound in core/battle/contact.pmr (without modifying meets, crosses, follow, touch, or overlaps_start) providing a provably sound conservative upper bound on d >= 0 for contact::meets(edge, solid, 0.0, d, 0.0) != none following L-SAG26UYNULBIZRSI
  - For every finite d >= 0 where meets(edge, solid, 0.0, d, 0.0) != none, farthest_z_bound returns some(ub) with finite ub >= d (including sawtooth f32 projection combs such as astra's k = 6.51925802230835e-8 disc counterexample, wide fields, near-parallel boxes/discs, and MAX_F32 clamping), rejects negative raw dimensions and non-finite inputs, stays bit-exact on constant m2k == 0 axes (rejecting axis-aligned near-miss discs), and stays tight within <= 0.1 mm on well-conditioned geometry
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass with zero content/ changes
---

# task/contact-farthest-z-bound

## Purpose
Add a provably sound, purely additive conservative upper bound `contact::farthest_z_bound` in `core/battle/contact.pmr` (following `L-SAG26UYNULBIZRSI`) so `core/battle/reach.pmr` (`U-GVAQZCA2ONG4AGXU`) can prove global overshoot exclusion (`d <= reach_m + 0.20 m`) without missing disconnected `f32` projection-rounding islands and without modifying runtime combat `meets`.

## Scope
In:
- `core/battle/contact.pmr` (purely additive, zero lines removed/changed in `meets`, `crosses`, `follow`, `touch`, `overlaps_start`): add `pub fn farthest_z_bound(edge: *forms::Shaft, solid: *forms::Solid) -> ?f32` using exact `f32` left-associated `xy_base` projection on `m2k == 0` axes, explicit affine IEEE 754 `f32` rounding envelopes (`err_k(d) = C_k + S_k * d`) on varying axes, exact 2D LP maximization for boxes (and circumscribed disc box), exact constant-XY `meets` disc interval when `m2x == m2y == 0`, fixed-radius convex ellipse-in-z-slab maximization for tilted discs, explicit negative raw dimension & non-finite rejection, and `MAX_F32` clamping / `next_up_f32` upward rounding.
- `core/battle/contact_test.pmr`: comprehensive unit and randomized soundness/tightness regressions (including `astra`'s sawtooth counterexample `k = 6.51925802230835e-8` asserting `ub >= 1.6875`, all 4 Round 1 counterexamples, wide-field, near-parallel boxes/discs, `MAX_F32` overflow clamping, negative raw dims, and dense randomized soundness fuzz verifying `meets(d) != none => ub >= d` plus `ub - d_hit <= 1e-4 m` tightness on normal geometry).
Out:
- `core/battle/reach.pmr` and `core/battle/reach_test.pmr` (moved to sibling `U-GVAQZCA2ONG4AGXU` `task/drawn-reach-validator-module`).
- Modifying runtime combat predicates (`meets`, `crosses`, `follow`, `touch`, `overlaps_start`) or `content/`.

## Context & constraints
- Architecturally re-scoped and split from `drawn-reach-validator` (`68cd62cd`) after `astra` Verification Pass 1 proved that `f32` `from.x(d)` staircase + linear `thin.enter(d)*way.x` produces a periodic sawtooth comb of disconnected `meets`-hit intervals inside near-parallel disc Piece 2 (`k = 6.51925802230835e-8`, hits at `d = 1.234375` and `d = 1.6875`), showing that a single-value exact global maximum cannot be guaranteed by finite probing whereas a provably sound conservative upper bound (`L-SAG26UYNULBIZRSI`) is both simpler (~220 lines) and mathematically airtight for overshoot exclusion.
- Reference commit `68cd62cd` on branch `drawn-reach-validator` is preserved read-only for tests and constants.

## Next
Branch `contact-farthest-z-bound` off `main`, dispatch Slot 2 (`coder` / `neon-xhigh`) to implement purely additive `contact::farthest_z_bound` + soundness/tightness tests, verify all 8 gates, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
