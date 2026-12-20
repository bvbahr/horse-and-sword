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
Add content-driven `horses` palette to `content/render/render.json` and `client/look.pmr`, bind uniforms in `client/render.pmr`, and upgrade `Surface.Horse` in `client/shaders.pmr` with 8 coat families, lateral eyes, muzzles, blazes, socks, and hooves.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
