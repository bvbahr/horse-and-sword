---
phase: finalize
parent: U-TZCXE3DR6OJFWGIB
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - core/battle/forms.pmr and core/battle/contact.pmr build, test, and load deterministically on top of core/shapes/{bodies,poses,units} with zero duplicated shape parsers, BAKE_BYTES_MOST = 16 MiB pre-allocation guard, proven conservative bounds (L-SAG26UYNULBIZRSI), and exact geometry defining overlap (L-LNF2X3KW4YE4BRXH)
  - Shape documents (bodies.json, poses.json, units.json) are hashed into Content.digest when loaded, with no silent fallback on missing or invalid shipped content
  - Client-vs-sim agreement tests verify every shipped fighter's rules blocks lie within 5 mm of drawn blocks across all poses, swept contact matches drawn block intersection within 2.5% on sampled pairs, and weapon motion stays within 5 cm median; all 5 gates pass with existing battle verdicts unchanged
---

# task/contact-geometry-and-digest

## Purpose
Port deterministic baked contact geometry (`core/battle/forms.pmr`, `core/battle/contact.pmr`), `Content.digest` hashing of render shape documents, `BAKE_BYTES_MOST = 16 MiB` reload-arena protection, and client-vs-sim agreement tests cleanly onto the shared `core/shapes/*` readers without changing existing battle verdicts.

## Scope
In:
- `core/battle/forms.pmr`, `core/battle/contact.pmr`, and their unit tests built directly on `core/shapes/{bodies,poses,units}` (zero duplicated JSON shape parsers).
- Hashing `bodies.json`, `poses.json`, and `units.json` into `Content.digest` in `core/battle/content.pmr` with explicit render-dir handling and no silent fallback on missing or invalid shipped content.
- Client-vs-sim agreement tests in `client/pose_test.pmr` (within 5 mm blocks across all poses, within 2.5% swept contact on sampled pairs including bearers, within 5 cm median weapon motion).
Out: changing melee verdicts or switching strikes to contact (later step after `s-weapon-lengths` and `s-body-turns`), host threading, save format changes, balance tuning, and `core/shapes/*` extraction (sibling `U-X7B4QGSF2ZI4HKES`).

## Context & constraints
- Second vertical child of `U-TZCXE3DR6OJFWGIB` (`slice/s-contact-shapes`, M2 `PLAN.md` Step `5l`); waits for sibling `U-X7B4QGSF2ZI4HKES` (`task/shared-shape-readers`) to merge onto `main`.
- Reference implementation with `astra`-verified `contact.pmr`, `shafts_near` exact near-parallel prefilter, `BAKE_BYTES_MOST = 16 MiB`, and independent agreement oracle is preserved on branch `s-contact-shapes` (`e9efbed` in `gpc21:/scratch/agent1/horse-and-sword/s-contact-shapes`).
- Follow `L-LNF2X3KW4YE4BRXH` and `L-SAG26UYNULBIZRSI`.

## Next
Ready to finalize and close after all 7 post-merge gates passed on `main` (`a8e96654`).

## Evidence
- Branch `contact-geometry-and-digest` (`ba51fe68`, `f16a7b64`, `cc1dbea1`, `e78b6474`, `f3818fae`) implemented deterministic `core/battle/forms.pmr` and `core/battle/contact.pmr` directly over `core/shapes/{bodies,poses,units}` with zero duplicated shape parsers, zero C `libm` trig, `BAKE_BYTES_MOST = 16 MiB` pre-allocation budget, full `WEAPON_SLOTS_MOST = 4` multi-weapon `SlotForms` support, and `Content.digest` shape hashing (`bodies.json`, `poses.json`, `units.json`) with restart-only watch in `dev/battle/reload.pmr`.
- Independent `astra` review (`horse-and-sword.contact-geometry-and-digest-review`, Round 1 `.7.md` -> Fix Round 1 `f3818fae` -> Verification Pass 1 `.11.md`): **`VERDICT: APPROVE`** (0 High, 0 Medium, 0 Low; resolved exact `closest_segments` near-parallel fallback, `poses::is_shield_limb` rig resolution, small `< 0.2 m` shield OBB preservation, and `(kind_idx, is_melee)` bake cache key).
- Client-vs-sim agreement tests (`client/pose_test.pmr`): 583 shipped blocks and 164 multi-weapon blocks match drawn blocks within `0.004978 mm <= 5 mm`, swept contact matches within `1.698%` / `2.153% <= 2.5%`, and max weapon motion median is `2.812 cm <= 5 cm`.
- Merged `--no-ff` onto `main` at `a8e96654` and passed all 7 post-merge gates (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/postmerge-contact-geometry.log`):
  - Cross-OS `pomar check . --os linux/macos/windows --deny-warnings`: pass (0 warnings)
  - `./toolchain/check-line-starts.sh` and `reuse lint --quiet`: pass
  - `mise run check`: 393 core + 274 client + 15 other (682 total) passed, 0 failed
  - `mise run check:traps`: 393 passed, 0 failed
  - `mise run net:hash`: 1t and 4t identical (`tick 3600: alive 3477, hash 0x556aa9448a79741c, ai 0x9b34fba64ea0ecc`)
  - `mise run save:resume`: all 4 uninterrupted-vs-resumed checks byte-identical
  - `mise run smoke`: pass (`smoke-resume` ok)

## Harvest
- [x] learning: Under L-SAG26UYNULBIZRSI, exact intersection degenerate-branch cutoffs (such as `meets` near-normal disc checks) must be far tighter than `BOUND_EPS_M` and evaluated at clipped `thin.enter` rather than `t = 0`, or exact queries accept grazing hits rejected by conservative prefilters
- [x] learning: Custom `testdata/` battle overlays that alter `melee.json` blow sets need a sibling `render/` directory now that `Content.load` enforces full weapon-to-rig blow parity through `core/shapes/units`
