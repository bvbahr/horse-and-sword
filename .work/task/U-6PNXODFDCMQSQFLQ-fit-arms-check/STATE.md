---
phase: finalize
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Pure-Pomar dev/fit_arms/check.pmr verifies full FK trajectory position & full-trajectory flat-angle drift, guard/parry/strike_least and global pose/parry scalar parity, default guards_with/strikes_with parity, non-chain limb parent/joint/added-limb invariants, multi-body landmarks/tags, and conflicting filter rejection
  - Melee and tuning parity in dev/fit_arms/check.pmr enforces core tick_hz range 1..1000 before parsing either melee ruleset and compares all unchanged melee gameplay and authored fields exactly at core loaded precision (f32/int/bool), matching emit.pmr core-f32 waist classification
  - Pure-Pomar in-memory tests in dev/fit_arms/check_test.pmr (zero temp-dir/write/remove filesystem mutations, every individual debug test <= 3s) prove every drift, melee exact-precision (including 2.0 vs 2.000005), tick_hz out-of-range (>1000 / <=0), f32 waist boundary (0.81999997 vs 0.84), non-chain reparenting, and follow-only blade roll tamper
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check all pass with zero changes outside dev/fit_arms/
---

# task/fit-arms-check

## Purpose
Deliver the pure-Pomar post-fit drift and melee/tuning parity checker (`dev/fit_arms/check.pmr` and `dev/fit_arms/check_test.pmr`) cleanly on top of `task/fit-arms-emit` (`U-4BYBVNHTV26K64QS`), enforcing exact core-precision melee gameplay parity and core `1..1000` `tick_hz` bounds before ruleset parsing.

## Scope
In:
- `dev/fit_arms/check.pmr`: full FK trajectory position & full-trajectory (raise/strike/follow/recover) flat-angle drift, guard/parry/`strike_least`, global `poses::Poses` parameters, default `guards_with`/`strikes_with` limb names, non-chain limb parent/joint/added-limb invariants, multi-body landmarks/tags (including rig-wide core-`f32` `waist_y` skirt/hips parity matching `emit.pmr` and full distant-LOD limb assignment parity), conflicting `--spec`/`--rig` filter rejection, unfiltered rig-set parity, and complete `battle/tuning.json` + `battle/melee.json` parity enforcing core `tick_hz` `1..1000` (`core/battle/content.pmr:725`) before parsing either ruleset and exact loaded-precision (`f32`/`int`/`bool`) equality on all unchanged melee gameplay and authored fields.
- `dev/fit_arms/check_test.pmr`: fast pure-Pomar in-memory tests (`<= 3 s` each, zero temp-dir/write/remove I/O) exercising `CheckReport.check_texts` / `check_rigs` across all 4 rig families and the full tamper matrix (including `2.0` vs `2.000005` `horse_stop.min_speed_mps`, `tick_hz` `0` / `1001` / `1000000000`, `0.81999997` vs `0.84` `f32` waist boundary, non-chain reparenting, follow-only blade roll, and distant-LOD tamper).
Out: JSON emission (`emit.pmr`, sibling `U-4BYBVNHTV26K64QS`); OS-split filesystem helpers (`fs*.{pmr,c}`), atomic multi-file commit/rollback (`io.pmr`), and the `fit-arms` CLI (`main.pmr`) (sibling `U-C3BQ5M7AICXEEFR6`); editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Split from `fit-arms-emit-and-check` (`65d55409`) to address the two `astra` Verification Pass 1 Medium findings in `check.pmr`'s melee/tuning parity layer (`check.pmr:1787,1939` `1e-5` tolerance allowing gameplay changes like `horse_stop.min_speed_mps` `2.0` -> `2.000005`; `check.pmr:242,2127` missing core `1..1000` `tick_hz` upper bound before ruleset parsing) plus core-`f32` waist parity (`check.pmr:1144`).
- Reference implementation on preserved branch `fit-arms-emit-and-check` (`65d55409`).
- Zero files touched outside `dev/fit_arms/`.

## Next
Delivered and verified on `main` (`80775b31`). Ready to finalize and close; unblocks sibling `U-C3BQ5M7AICXEEFR6` (`task/fit-arms-cli-and-atomic-io`).

## Evidence
- Commits `4d2478c9` (Round 1) and `9eccc91f` (Fix Round 1), merged `--no-ff` onto `main` at `80775b31`: adds pure-Pomar `dev/fit_arms/check.pmr` (2,299 lines) and pure in-memory `dev/fit_arms/check_test.pmr` (4,900 lines, zero temp-dir/write/remove mutations) with zero edits outside `dev/fit_arms/`.
- Independent review (`astra`, Round 1 `/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-check-review.01MAZSCTHW95GK31P4TC27X8NH.7.md` -> Fix Round 1 `9eccc91f` -> Verification Pass 1 `/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-check-review.01MAZSCTHW95GK31P4TC27X8NH.12.md`): both Round 1 Mediums resolved (`through`/`follow`/`strike_least` exact `f32` equality and bit-exact `#bitcast(u64)` baseline+fitted secondary-body FK deduplication); **`Verdict: APPROVE` (0 High, 0 Medium, 0 Low)**.
- Post-merge gates on `main` (`80775b31`): `pomar check . --os {linux,macos,windows} --deny-warnings` pass; `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check` pass; uncontended `pomar test dev -v --deny-warnings --timeout 3s` pass (`83 passed, 0 failed`, all 26 `check_test.pmr` tests `<= 3s`); `mise run check` pass (`773 passed, 0 failed`).

## Harvest
- [x] learning: L-UIE774XGJG5MJK53 (use Reader.open for partial JSON checks because std/json keeps duplicate keys)
