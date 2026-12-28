---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Aim all straight melee blows inward toward the man straight ahead (crosshair centerline) in content/render/poses.json (sword and bare_sword chop/thrust, spear overarm/underarm, lance overarm/underarm, with bearer_sword/bearer_lance inheriting via like) while keeping pose_test jump bounds and all render/pose/contact checks green
  - Slide the rabble ash_spear +0.17 m forward along its shaft in content/render/bodies.json (rabble_spear and rabble_captain across LODs and strip) and update content/render/corpses.json (rabble_speared) so ash_spear reaches consistently across spearman and rabble bodies
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass
---

# task/aim-straight-blows-and-rabble-spear

## Purpose
Aim straight melee blows toward the crosshair centerline and align the rabble's ash spear length with the spearman's — without changing gameplay reaches yet — so `slice/s-body-turns` fits turned bodies once against the final aimed poses and `task/drawn-reach-validator` (`U-XX5PPAMCIH6FD7SI`) can validate drawn reaches cleanly.

## Scope
In:
- `content/render/poses.json`: turn the striking arm's `yaw_deg` inward on straight blows (`sword` and `bare_sword` `chop`/`thrust`, `spear` `overarm`/`underarm`, `lance` `overarm`/`underarm`; `bearer_sword`/`bearer_lance` inherit via `like`) so the peak striking point meets a man standing squarely straight ahead (crosshair centerline), keeping `client/pose_test.pmr` jump bounds and all render/pose/contact tests green.
- `content/render/bodies.json` and `content/render/corpses.json`: slide the rabble's `ash_spear` +0.17 m forward along its shaft on `rabble_spear` and `rabble_captain` (all LOD forms + cloth strip) and update matching `rabble_speared` corpse strip joint so `ash_spear` reaches consistently (~2.50 m) across both spearman and rabble bodies.
- `client/pose_test.pmr`: cover `rabble_spear` and `rabble_captain` in fallen-shaft and corpse-drop checks and update synthetic parry distance for the shifted shaft.
Out:
- Drawn-reach measurement/validation helper (`core/battle/contact.pmr` + `core/battle/reach.pmr`, split into sibling `task/drawn-reach-validator` `U-XX5PPAMCIH6FD7SI`).
- Changing `content/battle/items.json` reaches, `content/battle/tuning.json` values, `brains.json`, balance values, or mounted standard bearer sword/lean.

## Context & constraints
- `slice/s-weapon-lengths/DESIGN.md` Step 2 ("Reach as drawn") and owner decisions on `drive-calls/2026-12-25j-weapon-lengths` (2026-12-26): *"the attack (peak striking point) should go where the cross hair is"* and *"yes"* to sliding the rabble's spear +17 cm forward.
- Landing aimed blows and the rabble spear shift BEFORE `slice/s-body-turns` Steps 4–7 prevents fitting turned arm poses twice.
- `D-ENMXGY6ZVKDLQPSP` hashes `poses.json`/`bodies.json` into `Content.digest`, while battle simulation rules (`net:hash`) stay unchanged because `items.json` reaches are NOT edited in this task.

## Next
All criteria verified on `main` (`9f8998c6`); ready to finalize, harvest learning, and close `U-73DWW2QCHPNBDDJG`.

## Evidence
- Commit `31ecef67` merged `--no-ff` onto `main` at `9f8998c6`:
  - Aimed straight melee blows inward toward the crosshair centerline in `content/render/poses.json` (`sword` & `bare_sword` `chop`/`thrust`, `spear` `overarm`/`underarm` with matching `wind_up` yaw shift preserving the 3.1° sweep and 12.0% jump headroom, `lance` `overarm`/`underarm`; `bearer_sword`/`bearer_lance` inherit via `like`).
  - Slid rabble `ash_spear` shaft, metal head, and cloth strip +0.17 m forward along the shaft axis across all 3 LODs of `rabble_spear` and `rabble_captain` in `content/render/bodies.json` and updated `rabble_speared` strip joint in `content/render/corpses.json`, with `client/pose_test.pmr` fallen-shaft/corpse-drop/parry coverage updated.
- Independent `astra` review (`%102` Round 1 `.5.md`): PASS with 0 findings on straight-blow aiming, unrelated poses, rabble spear alignment, and corpse alignment.
- All 7 post-merge gates passed on `main` (`9f8998c6`):
  - Cross-OS `pomar check . --os linux/macos/windows --deny-warnings`: 0 warnings (257.6 / 244.8 / 248.3 ms)
  - `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check`: all pass
  - `mise run check`: pass in 172.32 s (`703 passed, 0 failed`, including `client/pose_test.pmr`)
  - `mise run check:traps`: `393 passed, 0 failed`
  - `mise run net:hash`: 1t & 4t bit-identical at tick 3600 (`0x556aa9448a79741c`, matching pre-merge `main`) in 19.11 s
  - `mise run save:resume`: all 4 scenarios bit-identical in 27.16 s
  - `mise run smoke`: pass in 205.48 s

## Harvest
- [x] learning: shift `wind_up` arm yaw alongside straight-blow `strike` yaw when aiming melee blows inward so `pose_test` let-go jump headroom stays intact (recorded in closing commit)
