---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Add reusable core/battle/reach.pmr built directly on forms::Forms, contact::meets (exact contact at reach_m and reach_m + 0.20 m), and contact::farthest_box_z_bound (provably sound global overshoot exclusion <= reach_m + 0.20 m, failing closed with reader::Invalid on unexpected disc Trunk/Head solids) with zero duplicated geometry
  - Automated tests in core/battle/reach_test.pmr fail closed on disconnected contacts past reach + 0.20 m, >= 0.20 m mismatch, over-head miss, non-finite inputs, empty troops/units, unexpected disc Trunk/Head solids, and ranged slots with edges > 0, and verify measured drawn-reach bounds for all 65 shipped melee blow paths while leaving content/battle/items.json unchanged
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass
---

# task/drawn-reach-validator-module

## Purpose
Add the reusable drawn-reach measurement and fail-closed validation module (`core/battle/reach.pmr` + `core/battle/reach_test.pmr`) on top of `contact::meets` and `contact::farthest_box_z_bound` (`U-XX5PPAMCIH6FD7SI`), verifying exact landing contact at `reach_m` and provably sound global overshoot exclusion at `<= reach_m + 0.20 m`.

## Scope
In:
- `core/battle/reach.pmr` and `core/battle/reach_test.pmr`: port from audited commit `68cd62cd` (0 `astra` findings in Round 1 and Verification Pass 1), wired to `contact::meets` for exact landing contact at `reach_m` and `reach_m + 0.20 m` and to `contact::farthest_box_z_bound` (`U-XX5PPAMCIH6FD7SI`, failing closed with `reader::Invalid` on `contact::NotABox`) for provably sound global overshoot exclusion (`drawn_reach_bound_m <= reach_m + 0.20 m`), plus the 65-row shipped melee baseline table and disconnected/overhead/ranged/empty/non-finite/disc-target fail-closed regressions.
Out:
- `core/battle/contact.pmr` (`U-XX5PPAMCIH6FD7SI`).
- Editing `content/battle/items.json`, `tuning.json`, `brains.json`, or wiring load-time checks into `client/units.pmr` (follow-up once reach values & target body are set).

## Context & constraints
- Split from `U-XX5PPAMCIH6FD7SI` after `astra` Verification Pass 1 confirmed 0 findings in `reach.pmr`/`reach_test.pmr`. Waits for `U-XX5PPAMCIH6FD7SI` (`task/contact-farthest-box-z-bound`) to merge onto `main`.
- Reference commit `68cd62cd` on branch `drawn-reach-validator` is preserved read-only.

## Next
Waiting for sibling `U-XX5PPAMCIH6FD7SI` (`task/contact-farthest-box-z-bound`) to merge onto `main`, then branch `drawn-reach-validator-module` off `main`, wire `reach.pmr` + `reach_test.pmr` to `contact::farthest_box_z_bound`, verify all gates, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
