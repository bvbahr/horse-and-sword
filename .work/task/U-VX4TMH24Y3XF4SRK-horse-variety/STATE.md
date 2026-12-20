---
phase: finalize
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
In: content-driven equine palettes and coat groups in `content/render/render.json` and `client/look.pmr`; procedural coat/marking/eye/muzzle/sock/hoof detail and scale/lamellar barding armor shaders in `client/shaders.pmr`; chunky-under-jaw neck proportions and prominent heraldic warhorse barding in `content/render/bodies.json`; `horse_variety` showcase scenario, camera path, and `client/scenario_test.pmr` assertions; GPU benchmarks on `gpc21`; two reviewed owner dert rounds, shelf archive of study mount/cultural bodies, and visual notebook update.
Out: battle sim unit roster or balance changes (`content/battle/`), player/formation banner systems (`s-banners-avatars`), melee blow poses (`s-blow-poses`).

## Context & constraints
`D-2LJ2I6WHLDORPTKO` fixes horses as 8 rigid parts (body, neck, head, tail, 4 legs) with gear worn on the blocks, and `D-IXVTAKKSGLMVXCRF` / `PILLARS.md` require all palette values in content rather than hardcoded shader literals. `L-65HNXYHG5XWE4SGE` and `L-2ZNWEEULIXXER4L7` require warp-coherent distance gating in `BLOCK_FRAG` so 5,000-agent `render_bench` and `gfx_bench_5k` frame times stay unregressed on `gpc21`.

## Next

## Evidence
- `content/render/render.json`, `client/look.pmr`, `client/render.pmr`, `client/shaders.pmr`: 8 content-driven equine coats (`bay`, `chestnut`, `flaxen`, `seal_brown`, `black`, `dapple_grey`, `buckskin`, `roan`) with matched mane/point colours, lateral eyes with sky catchlight, velvety muzzles/nostrils, 4 facial marking families (`star`, `star+stripe`, `broad blaze`, `star+snip`), local-leg socks/stockings (`local_pos.y + 0.5`), and dark/amber hooves; verified by `mise run check`.
- `content/render/render.json`, `client/look.pmr`, `client/bodies.pmr`, `client/pose.pmr`, `client/shaders.pmr`: content-driven `coat_groups` (`warhorse` = 5 darker warhorse coats vs `common` = all 8 coats and `light` = 3 lighter scout coats) packed into `Instance.meta` byte 2 (`slot_byte`), plus chunky-under-jaw equine neck & crinet proportions (`head.x - 0.022 <= neck.x <= head.x - 0.008`, `crinet.x <= head.x - 0.005`) with fuller dorsal crest (`size.z = 0.33 m`) enforced in `client/scenario_test.pmr`.
- `client/shaders.pmr`, `content/render/bodies.json`, `content/render/scenarios/horse_variety.json`, `content/render/cameras/horse_variety.json`: prominent split heraldic caparison + mail chest stride-gusset/flank mail + leather/brass breaststrap + hooded crinet + flanged steel chamfron on `horse`, plus distance-gated procedural `eval_scale_armor` and `eval_lamellar_armor` in `Surface.Metal`; study mount tiers (`pasture_horse`, `pack_horse`, `courser_light`, `light_horseman`, `palfrey_saddle`, `mounted_noble`, `destrier_mail`, `man_at_arms_horse`) and cultural barding bodies (`cataphract`, `sarmatian`) archived in `horse-variety/study-bodies.json` and `handoff.md` on the dert shelf per owner Round 2 calls.
- Headless GPU benchmarks on `gpc21` (RTX 3080 Ti, `1920x1080`, 4x MSAA, `gritty_lowfi`, `tiered`, merge-ready branch synced with `origin/main` `1d1da72`):
  - `render_bench` (5,000 agents): `0.97 / 1.78 ms` p50/p99 (`1,030 / 561 fps`, gpu `0.87 / 1.43 ms`), whole army `0.93 / 1.27 ms` (`1,071 / 788 fps`, gpu `0.84 / 1.10 ms`) — unregressed.
  - `horse_variety` (47 agents, 1,489 blocks): `0.81 / 1.13 ms` p50/p99 (`1,239 / 885 fps`, gpu `0.66 / 0.98 ms`).

## Harvest
- [x] decision: Content-driven equine coat groups, procedural markings/eyes/socks/hooves, chunky-under-jaw neck clearance, prominent heraldic warhorse barding, and procedural scale/lamellar armor shaders (holding mount-tier and Cataphract/Sarmatian bodies on the shelf until unit tiers and cultural rosters land).
- [x] learning: Swinging articulated limb markings in `BLOCK_FRAG` must sample `local_pos.y + 0.5` rather than world `rel_y` (`world.y - v_ground_y`), otherwise socks, boots, and hooves slide up and down the limb over the gait cycle.
- [x] backlog: Field role-matched mount tiers (`courser_light`, `palfrey_saddle`, `pack_horse`, `destrier_mail`) and cultural Cataphract lamellar and Sarmatian scale barding from the `horse-variety` shelf archive once simulation unit tiers and cultural rosters land.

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
- 2026-12-20 applied Round 2 owner calls: tuned neck girth chunky right under jaw width with fuller dorsal crest, archived extra study mount and cultural barding bodies to dert shelf, pruned bodies.json cleanly for main, and moved phase execute → finalize
