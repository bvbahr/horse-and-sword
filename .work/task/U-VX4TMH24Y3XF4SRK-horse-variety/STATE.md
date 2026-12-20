---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Horse coat, mane, point, hoof, and marking palettes load from content/render/render.json without hardcoded shader RGBs, fixing uniform side-coloured manes while keeping 5,000-soldier render_bench unregressed
  - Surface.Horse renders 8 grounded coat families, lateral equine eyes, velvety muzzles/nostrils, facial stars/stripes/blazes/snips, per-leg socks/stockings, and matched dark/amber hooves locked to swinging leg coordinates
  - Mount tier prototypes (pasture horse, pack horse, light courser + light horseman, noble saddle palfrey, mail-barded warhorse, and caparisoned charger) and horse_variety showcase scenario load and pass mise run check
  - Reviewed owner sheet published on dert shelf with study renders and visual notebook updated to Studying
---

# task/horse-variety

## Purpose
Explore 8-block horse individuality and mount tier readability in gritty_lowfi: content-driven equine coat families with matched mane/point genetics, procedural facial blazes/eyes/muzzles, per-leg socks and hooves, cropped vs flowing grooming silhouettes, and a medieval mount/barding ladder.

## Scope
In: content-driven equine palettes in `content/render/render.json` and `client/look.pmr`; procedural coat/marking/eye/muzzle/sock/hoof detail in `client/shaders.pmr` (`Surface.Horse`); 8-block mount tier bodies and rider pairings in `content/render/bodies.json`; `horse_variety` showcase scenario, camera path, and `client/scenario_test.pmr` assertions; GPU benchmarks on `gpc21`; reviewed owner dert sheet and visual notebook update.
Out: battle sim unit roster or balance changes (`content/battle/`), player/formation banner systems (`s-banners-avatars`), melee blow poses (`s-blow-poses`).

## Context & constraints
`D-2LJ2I6WHLDORPTKO` fixes horses as 8 rigid parts (body, neck, head, tail, 4 legs) with gear worn on the blocks, and `D-IXVTAKKSGLMVXCRF` / `PILLARS.md` require all palette values in content rather than hardcoded shader literals. `L-65HNXYHG5XWE4SGE` and `L-2ZNWEEULIXXER4L7` require warp-coherent distance gating in `BLOCK_FRAG` so 5,000-agent `render_bench` and `gfx_bench_5k` frame times stay unregressed on `gpc21`.

## Next
Render Round 2 `gritty_lowfi` study shots (neck-girth before/after, prominent English barding, Sarmatian vs Cataphract vs English lineup, close-ups, and squadron ranks), verify 5,000-agent GPU benchmarks on `gpc21`, and publish the reviewed Round 2 dert sheet.

## Evidence
- `content/render/render.json`, `client/look.pmr`, `client/render.pmr`, `client/shaders.pmr`: 8 content-driven equine coats (`bay`, `chestnut`, `flaxen`, `seal_brown`, `black`, `dapple_grey`, `buckskin`, `roan`) with matched mane/point colours, lateral eyes with sky catchlight, velvety muzzles/nostrils, 4 facial marking families (`star`, `star+stripe`, `broad blaze`, `star+snip`), local-leg socks/stockings (`local_pos.y + 0.5`), and dark/amber hooves; verified by `mise run check` (`171d535`).
- `content/render/render.json`, `client/look.pmr`, `client/bodies.pmr`, `client/pose.pmr`, `client/shaders.pmr`: content-driven `coat_groups` (`warhorse` = 5 darker warhorse coats vs `common` = all 8 coats) packed into `Instance.meta` byte 2 (`slot_byte`), plus slimmer equine neck & crinet girths (`neck.x <= head.x - 0.035`) enforced in `client/scenario_test.pmr` (`deb4f10`).
- `client/shaders.pmr`, `content/render/bodies.json`, `content/render/scenarios/horse_variety.json`, `content/render/cameras/horse_variety.json`: prominent split heraldic caparison + mail + flanged chamfron barding on `horse` (English/Western), laced rectangular steel lamellar + riveted chainmail housing & veiled `kontos` rider (`cataphract_horse` + `cataphract_rider` -> `cataphract`), and overlapping rounded bronze-scale housing & conical-helm `gorytos` lancer (`sarmatian_horse` + `sarmatian_rider` -> `sarmatian`), with distance-gated procedural `eval_scale_armor` and `eval_lamellar_armor`.
- `content/render/bodies.json`, `content/render/scenarios/horse_variety.json`, `content/render/cameras/horse_variety.json`, `client/scenario_test.pmr`: 8-block mount and rider tier bodies (`pasture_horse`, `pack_horse`, `courser_light` + `light_rider` -> `light_horseman`, `palfrey_saddle` + `noble_rider` -> `mounted_noble`, `destrier_mail` -> `man_at_arms_horse`, and refined caparisoned `horse`) plus 8-keyframe `horse_variety` showcase scenario and unit tests (`148f5dd`).
- Headless GPU benchmarks on `gpc21` (RTX 3080 Ti, `1920x1080`, 4x MSAA, `gritty_lowfi`, Round 2 at `615dba3+` after merging `origin/main` `86a0498`):
  - `render_bench` (5,000 agents, `tiered`): `1.01 / 3.84 ms` p50/p99 (`994 / 260 fps`, gpu `1.05 / 1.88 ms`), whole army `0.95 / 2.11 ms` (`1,055 / 473 fps`, gpu `1.02 / 1.10 ms`); `full`: `5.51 / 11.44 ms` (gpu `4.01 / 4.33 ms`) — unregressed.
  - `gfx_bench_5k` (5,000 agents, `tiered`): `1.63 / 6.75 ms` p50/p99 (`613 / 148 fps`, gpu `1.86 / 2.66 ms`), whole army `0.63 / 1.24 ms` (`1,596 / 809 fps`, gpu `0.67 / 0.72 ms`); `full`: `4.44 / 11.63 ms` (gpu `3.46 / 3.99 ms`).
  - `horse_variety` (113 agents, up to 2,515 blocks including Sarmatian, Cataphract, and English squadrons): `0.86 / 3.72 ms` p50/p99 (`1,157 / 269 fps`, gpu `0.83 / 1.02 ms`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: Swinging articulated limb markings in `BLOCK_FRAG` must sample `local_pos.y + 0.5` rather than world `rel_y` (`world.y - v_ground_y`), otherwise socks, boots, and hooves slide up and down the limb over the gait cycle.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 added content-driven equine coat palette and procedural Surface.Horse markings, eyes, muzzles, socks, and hooves
- 2026-12-20 authored mount and barding tier bodies, horse_variety showcase scenario, camera path, and tests
- 2026-12-20 refined lateral eye and forehead star placement, formatted JSON content tables, rendered gritty_lowfi study shots, and verified 5k GPU benchmarks on gpc21
- 2026-12-20 widened horse_variety keyframes 3 and 5 so all leg-study heads and the 1.8 m farmer scale figure sit cleanly inside frame; published reviewed dert sheet
- 2026-12-20 synced origin/main (blow poses and formation banners) and recorded Round 1 owner calls
- 2026-12-20 added content-driven horse coat_groups (warhorse vs common) and slimmed equine neck girth below head cheek width
- 2026-12-20 authored prominent English caparisoned barding, Cataphract lamellar-and-mail barding, and Sarmatian bronze-scale barding with procedural scale/lamellar shaders and showcase pads
