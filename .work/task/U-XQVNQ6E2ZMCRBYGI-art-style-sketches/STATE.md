---
phase: execute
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
Await owner decisions on the cloth, banners & common-folk review sheet (`cloth-and-folk/cloth-and-folk.ask.json`): raised cavalry helmet clearance at `row_offset = 0`, upgraded cloth/banner shading & silhouettes, the 5 common-folk archetypes (`beggar`, `thrall`, `farmer`, `craftsman`, `peddler`), and next focus (including designing soldier variety before spiking it).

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

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: 96,000 rigid blocks (all 5,000 agents in nearest tier) with 2048² 9-tap PCF shadows, 4× MSAA MRT G-buffer, procedural faces/heraldry/materials, and screen-space ink outlines finish in 3.2–3.8 ms GPU p99 on gpc21, leaving >4× headroom under 60 fps.
- [ ] backlog: Check chosen art style on turd1 (Intel Iris Xe, 1,000 agents) before promoting post-M0 style rendering to main.
- [ ] learning: Skipping texelFetch on distant faces (face_vis <= 0.001 && ty >= 4) recovered 0.35 ms GPU p50 on 107k-block --detail full frames (2.97 -> 2.62 ms), keeping the 16x288 GL_R8UI face atlas within +0.01/+0.04 ms of c31825b.
- [ ] backlog: Mix client/pose.pmr's linear golden-ratio seed_byte with a 1-line xorshift when touching pose hashing, because its +56 index stride collides mod 18 in ((seed >> 4) + 5*(seed & 15)) % 18 whenever (seed & 15) >= 8.
- [ ] learning: Gating high-frequency cloth weave/noise in BLOCK_FRAG with many nested fwidth(phys_uv) branches hurt NVIDIA Ampere occupancy (+0.43 ms GPU on 108k-block full-detail); a small number of warp-coherent dist thresholds recovered GPU p99 to 3.90 ms (+0.03 ms vs 715fb9e).

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 Added surface metadata to rigid-block instances, medieval gear (helmets, shields, spears, swords, banners, lances, props), and the 5-angle art_showcase scenario.
- 2026-12-19 Implemented the multi-pass OpenGL style renderer (shadow map, procedural sky, procedural ground, material/face/heraldry/bevel/cel shaders, post-process outlines and tonemapping) and five art-style presets (painted_diorama, crisp_voxel, ink_banner, gritty_lowfi, heraldic_pastel) plus baseline; verified all 30 1080p comparison shots and llvmpipe smoke test.
- 2026-12-19 Measured 5,000-agent tiered and full-detail GPU benchmarks on gpc21 across all six styles and published 30 comparison shots + review sheet on the dert shelf (art-styles/).
- 2026-12-20 Upgraded gritty_lowfi materials per owner feedback: added Surface.Mail (4-in-1 riveted chainmail sleeves, coifs, skirts) and horse chamfrons, Cook-Torrance GGX PBR with procedural sky/horizon/ground reflection IBL, forged burnished steel & honed blade shaders, scarred shields, wool slub, scuffed leather, varied warhorse coats, normal-bumped wet mud, and gritty_sunbreak / gritty_dark_iron variants; verified 107k-block full-detail GPU bench (2.61/3.83 ms) and published before/after review sheet on the dert shelf (gritty-materials/).
- 2026-12-20 Integrated the 18 approved weathered warrior face masks (D-C56RD5VX7RJ525IP, face-studies/integration.md) into content/render/faces.json, client/faces.pmr, client/render.pmr (shared 16x288 GL_R8UI atlas), and client/shaders.pmr (front-only paint_face replacement with ordered distance fade and distant early-out); verified pixel-for-pixel round-trip, 256-seed coverage, all active styles + oblique voxel corner + unchanged baseline, and 5,000-agent GPU delta (+0.00/+0.00 ms tiered, +0.01/+0.04 ms full), and published the 0-row vs 1-row review sheet on the dert shelf (weathered-faces/).
- 2026-12-20 Applied weathered-faces review decisions: kept row_offset = 0 and raised the cavalry rider helmet + nasal bar above row 7 eyes; added Linen/Burlap/Straw/Skin surfaces, diagonal wool twill, stitched appliqué heraldry, belted pleats, leg puttees, 3-lappet gonfalons, two-segment tapered lance pennons, seam-continuous wind displacement, backlit banner translucency, 5 common-folk civilian archetypes (beggar, thrall, farmer, craftsman, peddler), cloth_and_folk showcase scenario, and client/scenario_test.pmr; verified 4/4 client tests, smoke + llvmpipe, and 5,000-agent GPU bench (1.09/1.79 ms tiered, 2.95/3.90 ms 108k-block full), and published cloth-and-folk review sheet on the dert shelf.
