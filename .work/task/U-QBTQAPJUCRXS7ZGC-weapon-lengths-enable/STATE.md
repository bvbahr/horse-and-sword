---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Content.load enforces drawn-reach parity on every battle load via core/battle/reach::check_weapon_reaches against the standing target kind named by render/units.json (reach_target, defaulting to swordsman when omitted), with reach.pmr diagnostics labelling conservative upper bounds accurately
  - Shipped weapon reaches, approved balance values (arming_sword 1.55 m and 10.5 dmg, ash_spear 2.5 m, hay_fork 2.4 m, cudgel 1.3 m, lance 2.72 m and 18.0 dmg kept per owner, long_mail 4.3 armour), tuning (look_every_ms 100, slow_within_ms 200, room_m 1.4, beset_m 0.6), and riders-who-leave (sim.pmr 14baaf2d and brains.json melee_fallback_s 1.0) are enabled on the branch with updated reach-relative tests and fail-closed load regressions
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, dp check, mise run check, check:traps, net:hash (1t and 4t agree), save:resume, smoke, and full mise run bench:trials report all pass
---

# task/weapon-lengths-enable

## Purpose
Wire load-time drawn-reach enforcement into `Content.load`, enable the owner-approved weapon reaches, room/spacing tuning, balance values, and riders-who-leave transition (`14baaf2d`) on a verified branch, and collect full trial metrics for the Step 7 owner review gate.

## Scope
In:
- `content/render/units.json`, `core/shapes/units.pmr`, `core/battle/forms.pmr`, `core/battle/reach.pmr`, `core/battle/content.pmr`: optional `"reach_target"` in `render/units.json` (set to `"swordsman"` in shipped content, defaulting to `"swordsman"` when omitted and failing closed if missing/mounted/standard), baked target index `forms.reach_target`, load-time `reach::check_weapon_reaches` inside `Content.load`, and `astra`'s Low diagnostic wording fix in `core/battle/reach.pmr:264,274` (`"drawn-reach upper bound"`).
- `core/battle/sim.pmr` + `core/battle/sim_test.pmr` + `content/battle/brains.json`: port commit `14baaf2d` (riders too near to charge enter `Melee` with `melee_fallback_s: 1.0`).
- `content/battle/items.json` and `content/battle/tuning.json`: enable approved weapon reaches (`arming_sword 1.55`, `ash_spear 2.5`, `hay_fork 2.4`, `cudgel 1.3`, `lance 2.72`), approved balance (`arming_sword.damage 10.5`, `long_mail.armour 4.3`, `lance.damage` kept at `18.0` per owner), and approved room tuning (`look_every_ms 100`, `slow_within_ms 200`, `room_m 1.4`, `beset_m 0.6`).
- Update tests that hardcoded old reaches/neutral tuning to derive from loaded unit reach where appropriate and add fail-closed load-time reach rejection tests.
- Run all verification gates and full `mise run bench:trials` report on the branch.
Out:
- Merging the enabled battle feel/balance content values onto `main` before the Step 7 owner review & playtest gate (`AGENTS.md`: `owner-only: feel and balance`; `DESIGN.md` Step 7).
- Closer `four_tiers` layout (separate commit after Step 7 approval so before/after `four_tiers` comparisons stay apples-to-apples).
- Mounted standard bearer one-handed sword + lean (`DESIGN.md` Step 8, separate branch/task).
- Touching `content/render/poses.json` or `dev/fit_arms/`.

## Context & constraints
- Follows `U-GVAQZCA2ONG4AGXU` (`core/battle/reach.pmr` merged at `60b21c75`).
- Reference design and owner calls: `/scratch/agent1/horse-and-sword/scratch/weapon-lengths/DESIGN.md`, `slice/s-weapon-lengths/STATE.md` (owner `2026-12-25j-weapon-lengths`: `lance.damage` stays at `18.0`, worth ratios reported without bands), and commit `14baaf2d` on branch `weapon-lengths`.
- Measured drawn reaches on `main`'s crosshair-aimed poses (`core/battle/reach_test.pmr`): `arming_sword 1.5555..1.6331 m` (`1.55`), `ash_spear 2.5011..2.6351 m` (`2.50`), `hay_fork 2.4281..2.4808 m` (`2.40`), `cudgel 1.3215..1.3707 m` (`1.30`), `lance 2.7285..2.9130 m` (`2.72` satisfies both blows within the `0.20 m` window).

## Next
Owner approved `merge` (`merge-weapon-lengths: merge`, `army-center-breakthrough-counts: keep`) on `drive-calls/2026-12-29-weapon-lengths-enable/weapon-lengths-enable.ask.json`. Merged onto `main` (`104412eb`), all post-merge gates green; finalizing and closing unit.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Branch weapon-lengths-enable (d341a8ea, pushed to origin/weapon-lengths-enable) passed all 8 local gates (cross-OS linux/macos/windows, mise run check, check:traps 410/410, net:hash 1t/4t exact match 0x96d4ee2f53ebfc43 / alive 3447, save:resume 4/4, smoke, bench:trials) and independent astra code review (0H/0M/0L, gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.weapon-lengths-enable-review.01MB01G91C5YAF79ATWB04X5DE.7.md). Fresh deb19 Step 6 tick re-measurement on d341a8ea remains open and is explicitly disclosed on the sheet.
- Step 7 owner review sheet published with 4 before/after clips, 8 stills, and raw baseline/branch logs (gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/step7-baseline, including coop-riders-summary.txt: 309.00/400 -> 253.00/400) at drive-calls/2026-12-29-weapon-lengths-enable/weapon-lengths-enable.ask.json; independently endorsed by astra (0H/0M/0L, reviews/astra-review.md, covers 4c277bef5b655646).
- Owner answered `drive-calls/2026-12-29-weapon-lengths-enable/weapon-lengths-enable.ask.json` (2026-12-29T16:49:53Z): `merge-weapon-lengths: merge`, `army-center-breakthrough-counts: keep`.
- Merged `--no-ff` onto `main` at `104412eb` (reconciling `core/battle/content_test.pmr` turned `sword` chop matcher and `core/net/testdata/sideways/render/poses.json` turned+aimed sideways strikes with `body-turns-content` on `main`).
- All post-merge gates passed on `main` `104412eb` (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/post-merge-weapon-lengths.log`): cross-OS `pomar check . --os linux|macos|windows --deny-warnings`, `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check` (`ok`), `mise run check` (`281.45 s`, `410/276/2/99/2/3/4` = 796 tests, 0 failed), `mise run check:traps` (`410/410`), `mise run net:hash` (`1t == 4t`, tick 3600 alive `3447`, hash `0x96d4ee2f53ebfc43`, ai `0xe1f7bb12d2d6883e`), `mise run save:resume` (`29.21 s`, 4/4 identical), and `mise run smoke` (`272.22 s`, `smoke-resume` PASS, `0` drops, `0` starved, `0` misses `> 0.25 m`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
