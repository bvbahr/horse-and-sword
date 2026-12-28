---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Add exact analytical contact::farthest_z in core/battle/contact.pmr matching contact::meets geometry and near-parallel/degenerate slab and disc semantics (without changing meets/crosses/follow/touch/overlaps_start), proven by unit and randomized boundary regressions in core/battle/contact_test.pmr
  - Add reusable core/battle/reach.pmr built directly on forms::Forms and contact (zero duplicated geometry) measuring drawn reach within +/-1 tick of landing against a standing foot man, failing closed on disconnected contacts, >=0.2 m mismatch, over-head miss, non-finite inputs, empty troops/units, and ranged slots with edges > 0, and verifying exact measured drawn reaches for all 5 shipped weapons while leaving content/battle/items.json unchanged
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass
---

# task/drawn-reach-validator

## Purpose
Build the exact analytical drawn-reach measurement and fail-closed validation helper (`contact::farthest_z` + `core/battle/reach.pmr`) directly on `core/battle/forms.pmr` and `core/battle/contact.pmr` so weapon reaches in `items.json` can be enforced against the drawn blows without duplicating geometry or drifting from `contact::meets` boundary semantics.

## Scope
In:
- `core/battle/contact.pmr` and `core/battle/contact_test.pmr`: add exact analytical `contact::farthest_z` alongside `contact::meets` (without modifying `meets`, `crosses`, `follow`, `touch`, or `overlaps_start`), reproducing `meets`'s exact box/disc inflation AND near-parallel/degenerate slab (`|way.{x,y,z}| < 1e-6`) and disc (`along_2 < 1e-12`) semantics, proven with unit regressions (including grazing 0.2 mm, 3D-rotated solids, interior-`t` disc tangent, and the near-parallel slab/disc boundary) plus randomized agreement tests against `meets`.
- `core/battle/reach.pmr` and `core/battle/reach_test.pmr`: reusable drawn-reach measurement and fail-closed validation helper built on `forms::Forms` and `contact` (`blow_meets_target`, `drawn_reach_m`, `foot_target_form`, `check_weapon_reaches`), checking trunk/head overlap within ±1 tick of landing (`timing.strike - 1`) against a standing foot man, rejecting disconnected intervals past `reach + 0.20 m`, `>= 0.20 m` mismatch, over-head miss, non-finite inputs, empty `troops`/`units`, and `is_ranged` slots whose baked form has `edges > 0`, and asserting tight measured drawn reaches for all 65 shipped melee blow paths while leaving `content/battle/items.json` unchanged.
Out:
- Modifying `content/render/{poses,bodies,corpses}.json` (covered by `U-73DWW2QCHPNBDDJG`).
- Changing `content/battle/items.json` reaches, `tuning.json`, `brains.json`, or wiring load-time enforcement into `client/units.pmr` (follow-up task once reaches/target-body are configured).

## Context & constraints
- Split from `U-73DWW2QCHPNBDDJG` after `astra` Verification Pass 1 approved all pose/spear changes (`31ecef67`) and resolved all 4 Round 1 reach findings, leaving one analytical consistency finding: `contact::farthest_z` must match `contact::meets`'s near-parallel handling (`abs(goes) < 1e-6` in `cut` at `contact.pmr:225`, plus disc `along_2 < 1e-12` at `contact.pmr:249`) without altering runtime combat semantics.
- Preserved reference commit `6bf16042` on branch `weapon-lengths-aim-and-reach` holds the prior implementation of `contact::farthest_z`, `reach.pmr`, and tests.
- Runtime combat (`meets`/`crosses`/`follow`/`touch`/`overlaps_start`) and `net:hash` must remain bit-identical to `main`.

## Next
Dispatch Slot 2 (`coder` / `neon-xhigh`) in a fresh worktree off `main` (after `U-73DWW2QCHPNBDDJG` lands) to implement `contact::farthest_z` with exact `meets` near-parallel/degenerate parity + `core/battle/reach.pmr` + regressions.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
