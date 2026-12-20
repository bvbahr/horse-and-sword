---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-19
success_criteria:
  - An art showcase scene frames infantry close-up, cavalry close-up, avatar eye-level battle line, and commander overview with worn medieval gear (helmets, shields, spears, swords, lances, banners)
  - At least five distinct art styles render cleanly in the OpenGL client from the same camera angles with real shadows, sky, ground, procedural faces, and material/shading contrast
  - Each style's 5,000-agent GPU frame time is measured on gpc21 alongside matched comparison screenshots
  - Comparison screenshots and a dert review sheet are published on the shelf for owner feedback, and all commits pass mise run check
---

# task/art-style-sketches

## Purpose
Prototype and compare distinct real-time OpenGL art styles for blocky rigid-part battles (6-block people, 8-block horses, worn gear, procedural faces, lighting, terrain, and atmosphere) in an isolated worktree so the owner can choose and steer a visual direction.

## Scope
In: Isolated worktree `art-style-sketches`; surface metadata on rigid-block instances; worn medieval gear silhouettes on the 6-block person and 8-block horse; curated 5-angle `art_showcase` scene; multi-pass OpenGL style renderer (shadow map, procedural sky, procedural ground, procedural faces/heraldry/materials, post-process outlines/tonemapping) driven by JSON presets; 5 distinct art styles + baseline; 5,000-agent `gpc21` GPU benchmarks; 1080p comparison shots and dert review sheet.
Out: Merging into `main` or modifying the M0 spike checkout; gameplay simulation changes; campaign-map rendering; external mesh/texture pipelines outside the rigid-block structure.

## Context & constraints
- Must not disturb the active M0 spike work in `gpc21:/home/agent2/devel/horse-and-sword`.
- Honors `D-2LJ2I6WHLDORPTKO` (6-block person, 8-block horse, worn gear on blocks, procedural face texture), `D-RKB3FDOC64LEBHNY` (grounded historical medieval flavour, no base-game magic), `D-4V36OLH2HLC3LFL4` (readable at avatar eye-level and commander overview), and `D-M3YZU7M3PKAOCSG2` / `D-BL4EQ7G7ZG3F3M3I` (5,000-agent 60 fps on `gpc21`, 1,000-agent on `turd1`).
- Strictly content-driven via `core/content/reader.pmr` (`content/render/styles/*.json`), zero silent fallbacks, all commits gated by `mise run check`.


## Next
Finalize and close `U-XQVNQ6E2ZMCRBYGI` on branch `art-style-sketches` with all durable decisions, learnings, and follow-up backlog items harvested; preserve branch `art-style-sketches` (`gpc21:/scratch/agent2/horse-and-sword/art-styles`) for future soldier-variety / inventory-item polish and post-M0 integration.

## Evidence
- `mise run check` on `83cee73`: `pomar check . --deny-warnings`, `pomar test core` (11/11), `pomar fmt --check`, `reuse lint`, `shellcheck`, and `dp check` all passed (exit 0).
- `mise run smoke` on `83cee73`: server + xvfb Mesa llvmpipe client `--frames 5` and `--scenario render_gate --frames 60` passed (exit 0).
- Rendered and visually verified all 30 matched 1920×1080 comparison shots (`baseline`, `painted_diorama`, `crisp_voxel`, `ink_banner`, `gritty_lowfi`, `heraldic_pastel` × 5 angles) and published on the dert shelf (`art-styles/`) with validated `art-styles.ask.json`.
- 5,000-agent GPU benchmarks on `gpc21` (RTX 3080 Ti, 1920×1080, 4× MSAA, release build; host load ~16.7):
  - Tiered `render_bench` (11,000 far-tier blocks, 539 frames) — frame p50/p99 ms, GPU p50/p99 ms:
    - `baseline`: 0.66 / 0.84 ms, GPU 0.60 / 0.61 ms
    - `heraldic_pastel`: 0.74 / 1.15 ms, GPU 0.91 / 0.99 ms
    - `crisp_voxel`: 1.02 / 1.18 ms, GPU 0.93 / 1.01 ms
    - `painted_diorama`: 1.10 / 1.52 ms, GPU 1.15 / 1.25 ms
    - `ink_banner`: 1.06 / 1.53 ms, GPU 1.17 / 1.32 ms
    - `gritty_lowfi`: 1.36 / 1.78 ms, GPU 1.38 / 1.59 ms
  - Full-detail upper bound (`--detail full`, all 5,000 agents in nearest tier = 96,000 blocks, 239 frames) — frame p50/p99 ms, GPU p50/p99 ms:
    - `baseline`: 2.76 / 3.49 ms, GPU 1.86 / 1.87 ms
    - `heraldic_pastel`: 3.75 / 4.31 ms, GPU 3.20 / 3.29 ms
    - `crisp_voxel`: 3.80 / 4.15 ms, GPU 3.28 / 3.37 ms
    - `painted_diorama`: 4.10 / 4.41 ms, GPU 3.51 / 3.61 ms
    - `ink_banner`: 4.09 / 4.46 ms, GPU 3.53 / 3.62 ms
    - `gritty_lowfi`: 4.21 / 4.70 ms, GPU 3.66 / 3.79 ms
- Gritty realistic materials pass (`Surface.Mail` 4-in-1 riveted chainmail, Cook-Torrance GGX PBR + procedural sky/horizon/ground IBL, forged burnished steel helms/blades/rivets, scarred shields, wool slub, scuffed leather, weathered faces, varied warhorse coats, normal-bumped wet mud; `gritty_lowfi`, `gritty_sunbreak`, `gritty_dark_iron` presets; `gritty_closeup` scenario):
  - `mise run check` and `mise run smoke` + Mesa llvmpipe `--style gritty_lowfi --frames 3` passed (exit 0).
  - 5,000-agent `gpc21` release bench (3,780 frames, load ~3.9→3.4):
    - `gritty_lowfi` tiered (up to 33,948 blocks): frame 1.09 / 1.77 ms (921 / 566 fps), GPU 1.06 / 1.80 ms.
    - `gritty_lowfi` `--detail full` (107,000 blocks): frame 3.18 / 4.44 ms (315 / 225 fps), GPU 2.61 / 3.83 ms.
  - Published before/after + macro close-ups + 3 gritty variants on dert shelf (`gritty-materials/gritty-materials.ask.json`).
- Weathered warrior faces handoff (`D-C56RD5VX7RJ525IP`, `face-studies/integration.md`):
  - Baked all 18 approved 16×16 masks (`content/render/faces.json`) from `face-studies/ranks.py` and loaded/validated strictly in `client/faces.pmr` + `client/faces_test.pmr`: 4,608/4,608 pixel-for-pixel round-trip match, 18/18 asymmetric tiles, kind 4 scar orientation verified in test and GPU renders, and 18/18 tiles (14–15 hits each), 256/256 `(tile, tone)` pairs, 90/90 `(tile, hair)` pairs across all 256 seeds.
  - Uploaded as one shared 16×288 `GL_R8UI` integer texture (`usampler2D`, `texelFetch`) on unit 1; replaced only the `+Z` front path in `paint_face` with ordered `1.0 - smoothstep(12.0, 42.0, dist)` distance fade, distant early-out before `texelFetch`, and configurable `row_offset` (`--face-row-offset` override for `0-row` vs `1-row` A/B review).
  - `mise run check`, `pomar test client --deny-warnings` (2/2), `mise run smoke`, and Mesa llvmpipe `--style gritty_lowfi --frames 3` passed (exit 0).
  - Matched 5,000-agent `gpc21` release bench (3,780 frames, 1920×1080, 4× MSAA, load 3.12→2.72) vs `c31825b`:
    - `gritty_lowfi` tiered (up to 33,948 blocks): frame 1.07 / 1.80 ms (935 / 556 fps), GPU 1.06 / 1.80 ms (delta +0.00 / +0.00 ms).
    - `gritty_lowfi` `--detail full` (107,000 blocks): frame 3.20 / 4.54 ms (312 / 220 fps), GPU 2.62 / 3.87 ms (delta +0.01 / +0.04 ms; adding the distant `face_vis` early-out recovered -0.35 ms GPU p50).
  - Published matched before/after, `0-row` vs `1-row` helmet-overlap A/B, weather presets, cross-style + oblique `crisp_voxel` + unchanged `baseline` shots on dert shelf (`weathered-faces/weathered-faces.ask.json`); removed superseded `art-styles/art-styles.ask.json` and marked `gritty-materials` applied.
- Cloth, banners & common-folk pass (acting on `weathered-faces` answers: keep `row_offset = 0`, raise cavalry helmet, deepen cloth/banners, explore 5 common-folk civilian archetypes):
  - Raised `rider` steel helm dome (`centre.y = 0.285`, `size.y = 0.185`, bottom `0.1925`) and shortened/raised nasal bar (`centre.y = 0.178`, `size.y = 0.135`, bottom `0.1105`) so row 7 eyes and brows clear cleanly at `row_offset = 0`; guarded brass spearhead finials against `is_blade`.
  - Added 4 new `Surface` variants (`Linen` 12, `Burlap` 13, `Straw` 14, `Skin` 15) in `client/bodies.pmr` and `client/shaders.pmr`, shared `agent_skin_tone` between faces and bare limbs, added 10 historical dye/material palette keys + third `folk` side in `content/render/sides.json`.
  - Upgraded cloth & banner craft in `client/shaders.pmr` and `content/render/bodies.json`: diagonal wool twill + yarn slub, stitched appliqué heraldry with whip-stitch seams & recessed drop shadow, multi-harmonic belted pleats, V-notch neckline slits, medieval puttee leg-bindings (`winigas`), waxed-canvas pavilion panels with vertical seams, 3-lappet gonfalons, two-segment tapered cavalry lance pennons, seam-continuous world-space wind displacement in both `SHADOW_VERT` and `BLOCK_VERT`, backlit cloth translucency, and albedo-tinted grazing cloth fuzz sheen.
  - Added 5 common-folk civilian archetypes across all 3 LOD tiers (`beggar`, `thrall`, `farmer`, `craftsman`, `peddler`) and the 7-angle `cloth_and_folk` showcase scenario & camera path.
  - Added `client/scenario_test.pmr` verifying `bodies.json`, `sides.json`, all 5 common-folk kinds, all 4 new surfaces, `rider`/`farmer`/`peddler` headgear eye-clearance, and all showcase scenarios.
  - `mise run check`, `pomar test client --deny-warnings` (4/4), `mise run smoke`, and Mesa llvmpipe `--scenario cloth_and_folk --style gritty_lowfi --frames 3` all passed (exit 0).
  - Matched 5,000-agent `gpc21` release bench (3,780 frames, 1920×1080, 4× MSAA, load 2.47→2.54) vs `715fb9e`:
    - `gritty_lowfi` tiered (up to 33,948 blocks): frame 1.09 / 1.79 ms (921 / 559 fps), GPU 1.09 / 1.79 ms (delta +0.03 / -0.01 ms GPU).
    - `gritty_lowfi` `--detail full` (108,000 blocks, +1,000 from cavalry trailing lance streamers): frame 3.66 / 6.37 ms (273 / 157 fps), GPU 2.95 / 3.90 ms (delta +0.33 / +0.03 ms GPU; >4.2× headroom under 16.67 ms).
  - Published matched before/after, 5-archetype close-ups & regional variants, backlit banners, weather presets, and cross-style shots on dert shelf (`cloth-and-folk/cloth-and-folk.ask.json`) and marked `weathered-faces` applied.
- Full-graphics +25% LOD benchmark suite & `turd1` validation prep (acting on `cloth-and-folk` answers: locked raised cavalry helm, locked cloth/banners, kept all 5 common-folk archetypes, built comprehensive graphics benchmark + `+25%` LOD evaluation):
  - Added `--lod-scale <float>` (`0.25..4.0`) in `client/main.pmr`, `client/render.pmr`, `client/shaders.pmr`, and `client/bench.pmr`, scaling both geometric LOD tier boundaries (`60 / 160 m` -> `75 / 200 m` at `1.25x`) and shader detail cutoffs (`paint_face` `12..42 m`, cloth micro-weave/dye/wind-weather cutoffs), and printing scenario/style/lod-scale and per-tier reach in `bench::report`.
  - Added `gfx_bench_1k` (1,000 agents, 22,670 full blocks) and `gfx_bench_5k` (5,000 agents, 111,536 full blocks) scenarios & 32 s deterministic camera paths (`content/render/scenarios/gfx_bench_{1k,5k}.json`, `content/render/cameras/gfx_bench_{1k,5k}.json`) exercising all 16 `Surface` classes (`0..15`), all 5 common-folk archetypes across `folk`/`west`/`east`, mail-clad swordsmen, spearmen, 3-lappet wind-animated backlit banners, heavy cavalry, pavilions, trees, boulders, stakes, wet-mud puddles, and the `60->75 m` / `160->200 m` LOD transition bands; verified by `test_gfx_bench_scenarios_exercise_all_surfaces` in `client/scenario_test.pmr`.
  - Added single-command Fish-safe runner `dev/bench-gfx.sh` (`turd1` 7-case and `gpc21` 16-case profiles) with GPU warmup, per-case host/GPU logging, and Markdown summary output.
  - `mise run check`, `pomar test client --deny-warnings` (5/5), `mise run smoke`, and Mesa llvmpipe `--scenario gfx_bench_1k --style gritty_lowfi --lod-scale 1.25 --frames 3` all passed (exit 0).
  - Clean `gpc21` release benchmarks (RTX 3080 Ti, 1920×1080, 4× MSAA, warm P0, load `3.2 -> 1.9`; `crush_1k` from full suite run):
    - `gfx_bench_1k` `baseline` tiered `1.00x` (peak 18,575 blocks): frame 0.45 / 0.92 ms (2,230 / 1,085 fps), GPU 0.40 / 0.60 ms.
    - `gfx_bench_1k` `gritty_lowfi` tiered `1.00x` (peak 18,575 blocks; full-tier mean 290 / max 818 agents): frame 1.04 / 1.64 ms (959 / 609 fps), GPU 0.94 / 1.33 ms.
    - `gfx_bench_1k` `gritty_lowfi` tiered `1.25x` (peak 21,401 blocks [+15.2%]; full-tier mean 418 / max 949 agents [+44.1%]): frame 0.98 / 1.58 ms (1,022 / 632 fps), GPU 0.88 / 1.25 ms.
    - `gfx_bench_1k` `gritty_lowfi` `full` `1.25x` (22,670 blocks): frame 1.14 / 1.75 ms (878 / 572 fps), GPU 1.09 / 1.38 ms.
    - `gfx_bench_1k` `gritty_sunbreak` tiered `1.25x`: frame 0.97 / 1.57 ms (1,026 / 636 fps), GPU 0.87 / 1.23 ms.
    - `crush_1k` (real battle sim + UDP loopback) `gritty_lowfi` tiered `1.00x` (peak 9,885 blocks): frame 0.75 / 1.66 ms, GPU 0.71 / 1.18 ms; `1.25x` (peak 10,750 blocks): frame 0.77 / 1.44 ms, GPU 0.74 / 1.20 ms (0 late host ticks).
    - `gfx_bench_5k` `baseline` tiered `1.00x` (peak 53,058 blocks): frame 1.15 / 1.91 ms (869 / 523 fps), GPU 0.90 / 1.36 ms.
    - `gfx_bench_5k` `gritty_lowfi` tiered `1.00x` (peak 53,058 blocks; full-tier mean 744 / max 1,920 agents): frame 1.57 / 2.42 ms (637 / 414 fps), GPU 1.42 / 2.02 ms.
    - `gfx_bench_5k` `gritty_lowfi` tiered `1.25x` (peak 66,367 blocks [+25.1%]; full-tier mean 1,142 / max 2,766 agents [+53.5%]): frame 1.74 / 2.97 ms (574 / 337 fps), GPU 1.58 / 2.15 ms (delta +0.16 / +0.13 ms GPU).
    - `gfx_bench_5k` `gritty_lowfi` `full` `1.25x` (111,536 blocks): frame 3.56 / 4.59 ms (281 / 218 fps), GPU 2.88 / 3.75 ms (>4.4× headroom under 16.67 ms).
    - `gfx_bench_5k` `gritty_sunbreak` / `gritty_dark_iron` tiered `1.25x`: GPU 1.59 / 2.17 ms and 1.59 / 1.99 ms.
    - `render_bench` continuity (`gritty_lowfi` `full` `1.00x`, 108,000 blocks): frame 3.38 / 4.60 ms, GPU 2.66 / 3.77 ms (zero regression from `lod_scale` uniform).
  - Published `turd1` validation notes, `gpc21` tables, 11 WebP verification & LOD `1.00x` vs `1.25x` comparison shots, and review sheet on dert shelf (`turd1-validation/turd1-validation.ask.json`); marked `cloth-and-folk` applied.
- Real `turd1` hardware validation & `+25%` LOD adoption (`turd1` Intel Core i7-1185G7, Intel Iris Xe TGL GT2, Debian 13, Mesa 25.0.7, native GL window `1916×1041`, 4× MSAA, commit `f44c248`, load `0.6–1.2`):
  - `gfx_bench_1k` `baseline` tiered `1.00x`: frame 3.28 / 5.14 ms (305 / 194 fps), GPU 2.92 / 4.65 ms.
  - `gfx_bench_1k` `gritty_lowfi` tiered `1.00x` (`60 / 160 m`): frame 9.73 / 14.48 ms (103 / 69 fps), GPU 9.37 / 14.22 ms.
  - `gfx_bench_1k` `gritty_lowfi` tiered `1.25x` (`75 / 200 m`): frame 11.17 / 15.99 ms (89 / 63 fps), GPU 10.81 / 15.70 ms (holds >60 fps even at p99, well inside `D-SI2UIL3H3IARI4KM` 60 fps p50 / >30 fps p99 target).
  - `gfx_bench_1k` `gritty_lowfi` `full` `1.25x` (all 1,000 agents full-tier = 22,670 blocks): frame 13.14 / 16.65 ms (76 / 60 fps), GPU 12.81 / 16.38 ms.
  - `gfx_bench_1k` `gritty_sunbreak` tiered `1.25x`: frame 11.11 / 16.12 ms (90 / 62 fps), GPU 10.75 / 15.76 ms.
  - `crush_1k` (live single-player sim + UDP loopback) `gritty_lowfi` tiered `1.00x`: frame 9.80 / 15.27 ms (102 / 65 fps), GPU 9.47 / 14.94 ms; `1.25x`: frame 10.19 / 15.20 ms (98 / 66 fps), GPU 9.83 / 14.88 ms (0 late host ticks, host sim tick 0.32 / 1.13 ms).
  - Adopted `+25%` LOD as the new default per owner approval (`extend-lod-25`): updated `content/render/render.json` tiers to `full: 75 m, mid: 200 m`, scaled default fragment shader detail cutoffs in `client/shaders.pmr` by `1.25x` (`15 / 52.5 m` faces, `32.5 / 40 / 47.5 / 50 m` cloth/banners), and updated `dev/bench-gfx.sh` to benchmark `0.80` (legacy `60 / 160 m`) vs `1.00` (new `75 / 200 m` default).
- Rolling terrain, medieval cart road & foliage/props pass (acting on `haze-ab` answers: clear-sky horizon fog locked, next focus Terrain & Foliage):
  - Added shared analytical heightfield & S-curving medieval cart road (`client/terrain.pmr`, configured via `content/render/render.json` `terrain` block: `valley_radius_m: 95.0`, `hill_height_m: 36.0`, `undulation_m: 2.1`, `road_half_width_m: 3.2`, `ground_extent_m: 3600.0`), CPU-precomputed `112×112` warped terrain lattice VBO (`pos` + analytical `normal`) in `client/render.pmr`, CPU grounding of all agents/props + per-instance `ground_y: f32` attribute (`Instance` 60 bytes, attrib 7) in `client/pose.pmr` (eliminating all vertex-shader terrain math from `GROUND_VERT`, `BLOCK_VERT`, and `SHADOW_VERT`), terrain-following cameras in `client/stage.pmr`, and unchanged flat `Terrain.flat()` for `baseline` in `client/main.pmr`.
  - Upgraded `GROUND_FRAG` in `client/shaders.pmr` with analytical-derivative `vnoise_d` northern European moorland/heather/sedge/pasture biomes, slope-driven craggy slate scree, sculpted S-curving cart road with twin wheel ruts, pebbles, grassy crown & rut rainwater puddles (guarded outside the road corridor), and upgraded `BLOCK_FRAG` for crisp botanical leaf clusters with rounded bough normals and backlit translucency (`Surface 9`), silver birch lenticel bark / furrowed oak-pine bark / split-rail fences (`Surface 5`), and rough-hewn mossy dry-stone walls & craggy field boulders (`Surface 10`), using exact `rel_y = world.y - ground_y`.
  - Upgraded `pine_tree`, `oak_tree`, and `boulder` silhouettes (grounded skirts below `y = 0`, 3-block far LOD spires/domes) and added 5 new medieval landscape prop kinds (`birch_tree`, `bush`, `stump_log`, `stone_wall`, `wood_fence`) in `content/render/bodies.json` & `content/render/sides.json`, plus the 6-angle `terrain_showcase` scenario & camera path and `test_terrain_heightfield_properties` in `client/scenario_test.pmr`.
  - `mise run check`, `pomar test client --deny-warnings` (6/6), `mise run smoke` (server + xvfb Mesa 25.0.7 llvmpipe client `--frames 5` and 60-frame `render_gate`), and true Mesa 25.0.7 llvmpipe (`--scenario terrain_showcase --style gritty_lowfi --frames 3`) all passed (exit 0).
  - Warm-P0 `gpc21` release benchmarks (RTX 3080 Ti, 1920×1080, 4× MSAA, `1440–1785 MHz P0`, load ~13–17):
    - `gfx_bench_1k` `gritty_lowfi` tiered (peak 21,511 blocks): frame 0.92 / 2.17 ms (1,083 / 461 fps), GPU **0.93 / 1.40 ms** (delta **+0.05 / +0.15 ms** vs flat quad `0.88 / 1.25 ms`, down from pre-optimization `2.11 / 4.31 ms`).
    - `gfx_bench_1k` `gritty_lowfi` `full` (22,795 blocks): frame 1.22 / 2.08 ms (822 / 481 fps), GPU **1.21 / 1.52 ms** (delta +0.12 / +0.14 ms vs `1.09 / 1.38 ms`).
    - `gfx_bench_1k` `gritty_sunbreak` tiered (`1785 MHz` P0): frame 0.85 / 1.99 ms (1,174 / 502 fps), GPU **0.84 / 1.30 ms** (vs `0.87 / 1.23 ms`).
    - `terrain_showcase` `gritty_lowfi` tiered (407 agents, all 8 prop kinds, peak 6,454 blocks): frame 0.66 / 1.23 ms (1,516 / 814 fps), GPU **0.73 / 1.00 ms** (2.5× faster than pre-optimization `1.85 / 2.19 ms`).
    - `gfx_bench_5k` `gritty_lowfi` tiered (`1215 MHz` P0, peak 66,311 blocks): frame 1.85 / 4.01 ms (540 / 250 fps), GPU **2.05 / 2.92 ms** (whole army in view: 0.85 / 1.86 ms frame, 1.10 / 1.14 ms GPU; >5.7× headroom under 16.67 ms).
  - Published matched before/after sliders (`gfx_bench_1k`, `gfx_bench_5k`, `art_showcase`), all 6 `terrain_showcase` angles, weather presets (`gritty_sunbreak`, `gritty_dark_iron`), flat `baseline` check, and review sheet on dert shelf (`terrain-and-foliage/terrain-and-foliage.ask.json`).
- Applied `terrain-and-foliage` owner answers (`lock-relief-as-is`, `lock-ground-and-road`, `lock-foliage-and-props`, `wrap-art-sketches`):
  - Gated standing cart-road rainwater puddles in `client/shaders.pmr` (`GROUND_FRAG`) on recent rain (`wetness > 0.50` via `smoothstep(0.50, 0.78, wetness)`), lowered dry presets (`gritty_lowfi.json` `wetness: 0.25`, `gritty_sunbreak.json` `wetness: 0.0`), and kept standing storm puddles on `gritty_dark_iron.json` (`wetness: 0.95`).
  - Visually verified dry puddle-free cart roads on `gritty_lowfi` and `gritty_sunbreak` vs standing puddles on `gritty_dark_iron`; `mise run check`, `pomar test client --deny-warnings` (6/6), and `mise run smoke` all passed (exit 0).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: 96,000 rigid blocks (all 5,000 agents in nearest tier) with 2048² 9-tap PCF shadows, 4× MSAA MRT G-buffer, procedural faces/heraldry/materials, and screen-space ink outlines finish in 3.2–3.8 ms GPU p99 on gpc21, leaving >4× headroom under 60 fps. (Recorded in `L-2ZNWEEULIXXER4L7`.)
- [x] backlog: Check chosen art style on turd1 (Intel Iris Xe, 1,000 agents) before promoting post-M0 style rendering to main. (Verified on `f44c248`: `gritty_lowfi` holds 89 / 63 fps on `gfx_bench_1k` and 98 / 66 fps on live-sim `crush_1k` at `75 / 200 m` LOD, and 76 / 60 fps even with all 1,000 agents in full tier; post-terrain re-check tracked in `B-Y5GV7JXAMGNA3L54`.)
- [x] learning: On turd1 (Intel Iris Xe TGL GT2, 1916x1041, 4x MSAA), the full 16-surface gritty_lowfi stack at 1,000 agents runs at 9.37/14.22 ms GPU (103/69 fps) at 60/160 m LOD and 10.81/15.70 ms GPU (89/63 fps) at 75/200 m LOD (+1.44/+1.48 ms GPU for +44% full-tier agents), holding >=60 fps even at p99 across gfx_bench_1k (tiered & full) and live-sim crush_1k. (Recorded in `L-2ZNWEEULIXXER4L7`.)
- [x] backlog: Chunk uplink acks in client/served.pmr on main too (when a slow frame such as debug llvmpipe smoke queues >255 snapshot acks, uplink::encode panics in put_u8 unless acks are split per datagram). (Recorded in `B-JUUCNX2F22CDBP53`.)
- [x] decision: Keep default clear-sky presets on horizon-only fog (240 -> 1300 m) and make weather/haze orthogonal to visual styles via per-preset plausible haze ranges (rather than permanently baking heavy mist into gritty_lowfi), and gate ground rainwater puddles on recent rain (`wetness > 0.50`). (Recorded in `D-V7NZ7OSX5GAO4YUZ`.)
- [x] decision: Lock `gritty_lowfi` + forged PBR materials, 18 weathered faces (`row_offset = 0`), cloth/common folk, +25% `75 / 200 m` LOD, rolling valley terrain, cart road, and medieval foliage/props as the post-M0 battle art direction. (Recorded in `D-ZH3RZGOSY5JDPI3L`.)
- [x] learning: Skipping texelFetch on distant faces (face_vis <= 0.001 && ty >= 4) recovered 0.35 ms GPU p50 on 107k-block --detail full frames (2.97 -> 2.62 ms), keeping the 16x288 GL_R8UI face atlas within +0.01/+0.04 ms of c31825b. (Recorded in `L-65HNXYHG5XWE4SGE`.)
- [x] backlog: Mix client/pose.pmr's linear golden-ratio seed_byte with a 1-line xorshift when touching pose hashing, because its +56 index stride collides mod 18 in ((seed >> 4) + 5*(seed & 15)) % 18 whenever (seed & 15) >= 8. (Recorded in `B-26H5EQYEHPIMCVJP`.)
- [x] learning: Gating high-frequency cloth weave/noise in BLOCK_FRAG with many nested fwidth(phys_uv) branches hurt NVIDIA Ampere occupancy (+0.43 ms GPU on 108k-block full-detail); a small number of warp-coherent dist thresholds recovered GPU p99 to 3.90 ms (+0.03 ms vs 715fb9e). (Recorded in `L-65HNXYHG5XWE4SGE`.)
- [x] learning: Extending LOD cutoffs by +25% (60/160 m -> 75/200 m + 25% shader detail distance) grows full-tier agents by +44% on gfx_bench_1k and +53.5% on gfx_bench_5k (peak blocks 53,058 -> 66,367), yet adds only +0.16 ms GPU p50 (+0.13 ms GPU p99) on gpc21 (1.58 / 2.15 ms tiered; 2.88 / 3.75 ms at 111,536 full-tier blocks). (Recorded in `L-2ZNWEEULIXXER4L7`.)
- [x] learning: Precomputing the static 112x112 terrain mesh + normals once on CPU, passing per-instance ground_y (eliminating all vertex-shader heightfield trig from SHADOW/BLOCK/GROUND_VERT), replacing finite-difference fbm stacks in GROUND_FRAG with analytical-gradient vnoise_d, and guarding road/rut/puddle ALU outside the road corridor cut rolling-terrain GPU cost from 2.11/4.31 ms down to 0.93/1.40 ms on gfx_bench_1k (+0.05/+0.15 ms over flat ground) and 1.85/2.19 ms down to 0.73/1.00 ms on terrain_showcase. (Recorded in `L-65HNXYHG5XWE4SGE`.)
- [x] backlog: Continue art-style-sketches polish later (soldier variation ladder, item/inventory visual models, turd1 terrain re-check, post-M0 integration). (Recorded in `B-Y5GV7JXAMGNA3L54`.)

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 Added surface metadata to rigid-block instances, medieval gear (helmets, shields, spears, swords, banners, lances, props), and the 5-angle art_showcase scenario.
- 2026-12-19 Implemented the multi-pass OpenGL style renderer (shadow map, procedural sky, procedural ground, material/face/heraldry/bevel/cel shaders, post-process outlines and tonemapping) and five art-style presets (painted_diorama, crisp_voxel, ink_banner, gritty_lowfi, heraldic_pastel) plus baseline; verified all 30 1080p comparison shots and llvmpipe smoke test.
- 2026-12-19 Measured 5,000-agent tiered and full-detail GPU benchmarks on gpc21 across all six styles and published 30 comparison shots + review sheet on the dert shelf (art-styles/).
- 2026-12-20 Upgraded gritty_lowfi materials per owner feedback: added Surface.Mail (4-in-1 riveted chainmail sleeves, coifs, skirts) and horse chamfrons, Cook-Torrance GGX PBR with procedural sky/horizon/ground reflection IBL, forged burnished steel & honed blade shaders, scarred shields, wool slub, scuffed leather, varied warhorse coats, normal-bumped wet mud, and gritty_sunbreak / gritty_dark_iron variants; verified 107k-block full-detail GPU bench (2.61/3.83 ms) and published before/after review sheet on the dert shelf (gritty-materials/).
- 2026-12-20 Integrated the 18 approved weathered warrior face masks (D-C56RD5VX7RJ525IP, face-studies/integration.md) into content/render/faces.json, client/faces.pmr, client/render.pmr (shared 16x288 GL_R8UI atlas), and client/shaders.pmr (front-only paint_face replacement with ordered distance fade and distant early-out); verified pixel-for-pixel round-trip, 256-seed coverage, all active styles + oblique voxel corner + unchanged baseline, and 5,000-agent GPU delta (+0.00/+0.00 ms tiered, +0.01/+0.04 ms full), and published the 0-row vs 1-row review sheet on the dert shelf (weathered-faces/).
- 2026-12-20 Applied weathered-faces review decisions: kept row_offset = 0 and raised the cavalry rider helmet + nasal bar above row 7 eyes; added Linen/Burlap/Straw/Skin surfaces, diagonal wool twill, stitched appliqué heraldry, belted pleats, leg puttees, 3-lappet gonfalons, two-segment tapered lance pennons, seam-continuous wind displacement, backlit banner translucency, 5 common-folk civilian archetypes (beggar, thrall, farmer, craftsman, peddler), cloth_and_folk showcase scenario, and client/scenario_test.pmr; verified 4/4 client tests, smoke + llvmpipe, and 5,000-agent GPU bench (1.09/1.79 ms tiered, 2.95/3.90 ms 108k-block full), and published cloth-and-folk review sheet on the dert shelf.
- 2026-12-20 Applied cloth-and-folk review decisions (locked cavalry helm, cloth/banners, and 5 common-folk archetypes) and built the full-graphics +25% LOD benchmark suite: added --lod-scale override across geometric LOD tiers and shader detail cutoffs, gfx_bench_1k (1,000 agents) and gfx_bench_5k (5,000 agents) scenarios exercising all 16 Surface classes, scenario coverage test, and dev/bench-gfx.sh runner for turd1 and gpc21; measured clean gpc21 reference matrix (1.58/2.15 ms GPU at 5,000 agents +25% LOD; 0.88/1.25 ms GPU at 1,000 agents +25% LOD) and published turd1-validation review sheet on the dert shelf.
- 2026-12-20 Recorded real turd1 (Intel Iris Xe) full-graphics validation results (89/63 fps on gfx_bench_1k and 98/66 fps on live-sim crush_1k at +25% LOD, 76/60 fps even at --detail full) and adopted +25% LOD (full 75 m, mid 200 m, +25% shader detail cutoffs) as the new default in content/render/render.json and client/shaders.pmr; marked turd1-validation applied.
- 2026-12-20 Ran haze A/B review (haze-ab/) and applied owner decisions: moved gritty_lowfi and gritty_sunbreak to clear-sky horizon-only fog (240 -> 1300 m), tuned gritty_dark_iron storm mist to 60 -> 340 m, and noted orthogonal weather/haze ranges in Harvest.
- 2026-12-20 Implemented rolling analytical terrain & medieval cart road (client/terrain.pmr, CPU-precomputed 112x112 terrain VBO, per-instance ground_y, terrain-following cameras, flat baseline preservation), analytical-gradient GROUND_FRAG (moorland/heather/sedge biomes, slope slate scree, cart road with ruts & puddles), botanical foliage/bark/dry-stone/boulder shaders, upgraded pine/oak/boulder silhouettes + 5 new props (birch_tree, bush, stump_log, stone_wall, wood_fence), and 6-angle terrain_showcase; verified all checks/tests/llvmpipe and warm-P0 gpc21 GPU delta (+0.05/+0.15 ms on gfx_bench_1k, 0.73/1.00 ms on terrain_showcase) and published terrain-and-foliage review sheet on dert shelf.
- 2026-12-20 phase execute → finalize
- 2026-12-20 Applied terrain-and-foliage owner answers: gated ground rainwater puddles on recent rain (wetness > 0.50), harvested decisions (D-ZH3RZGOSY5JDPI3L, D-V7NZ7OSX5GAO4YUZ), learnings (L-2ZNWEEULIXXER4L7, L-65HNXYHG5XWE4SGE), and follow-up backlog items (B-Y5GV7JXAMGNA3L54, B-JUUCNX2F22CDBP53, B-26H5EQYEHPIMCVJP), and closed unit on art-style-sketches.
