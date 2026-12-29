---
phase: finalize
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
Delivered and verified on `main` (`60b21c75`). Ready to finalize and close; fold `astra`'s Low diagnostic wording nit (`core/battle/reach.pmr:264,274`: label `measured` as `"drawn-reach upper bound"`) into the follow-up load-time wiring task under `U-YSXROH2DZUKYP4PQ`.

## Evidence
- Commit `fce74d1b` (`Add core/battle/reach drawn-reach measurement and fail-closed validator`), merged `--no-ff` onto `main` at `60b21c75`: adds `core/battle/reach.pmr` (332 lines) and `core/battle/reach_test.pmr` (1,667 lines) built directly on `forms::Forms`, `contact::meets`, and `contact::farthest_box_z_bound` (`U-XX5PPAMCIH6FD7SI`), failing closed with `reader::Invalid` on `contact::NotABox`, with zero changes to `content/battle/items.json`.
- Independent review (`astra`, Round 1, `/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.drawn-reach-validator-module-review.01MAZV1BZZWKABFMABQH3P3M7T.7.md`): `Verdict: APPROVE` (0 High, 0 Medium, 1 Low diagnostic wording nit at `core/battle/reach.pmr:264,274`, carried into the follow-up load-time wiring task).
- 65 shipped melee blow paths verified for soundness and tightness (`max_gap_m = 4.529953e-06 m <= 1e-4 m`, 0 soundness violations), plus fail-closed regressions for disconnected contacts past `reach + 0.20 m`, `>= 0.20 m` mismatch, over-head miss, non-finite inputs, empty troops/units, unexpected disc Trunk/Head solids, and ranged slots with `edges > 0`.
- Post-merge gates on `main` (`60b21c75`): `pomar check . --os {linux,macos,windows} --deny-warnings` pass; `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check` pass; `mise run check` pass (747 tests, 0 failed); `mise run check:traps` pass (405/405); `mise run net:hash` pass (1t/4t exact match `0x556aa9448a79741c`, ai `0x9b34fba64ea0ecc`, unchanged from `main`); `mise run save:resume` pass (4/4 scenarios); `mise run smoke` pass (`smoke-resume` ok).

## Harvest
<!-- No separate durable records needed: contact/geometry learnings harvested on U-XX5PPAMCIH6FD7SI; Low diagnostic wording nit at core/battle/reach.pmr:264,274 folded into follow-up load-time wiring task under U-YSXROH2DZUKYP4PQ. -->
