# PLAN — Weather & Time of Day Round 2: Seasons & Weather/Precipitation (`U-RN6WJNORQVGA657F`)

*(Revised to incorporate all `6.3-astra medium` Plan+Design review findings, including independently compilable/parity-preserving commits in B7 and full parity/benchmark matrices in I9–I10.)*

## Step 1 — Plan + Design Review (Mandatory `6.3-astra medium`) — Complete
- Initialized `task/weather-tod-r2` (`U-RN6WJNORQVGA657F`) with `STATE.md`, `DESIGN.md`, `PLAN.md` (`794d83d`).
- Completed `agent-herder` review (`horse-and-sword.review-design`, gen `01MABXXWMD6BZ803ZW037CHZSV`, `openai-codex/gpt-6.3-astra`, `--thinking medium`); addressed all 7 Blocking (`B1–B7`), 10 Important (`I1–I10`), and 4 Minor (`M1–M4`) findings in revised `DESIGN.md` and `PLAN.md`.
- Transition `U-RN6WJNORQVGA657F` to `execute`.

## Step 2 — Content Schema, `Surface.Evergreen` Neutral Migration, and CPU Composition (Independently Green Commit)
- Add `Surface.Evergreen` (`30u`, `"evergreen"`) to `client/bodies.pmr`; migrate `pine_tree` across all 3 LOD forms in `content/render/bodies.json`; update `SHADOW_VERT`, `BLOCK_VERT`, and `BLOCK_FRAG` in `client/shaders.pmr` with shared `is_foliage = (surface == 9u || surface == 30u)` (wind, shading, mud-splatter exclusion, backlit translucency) so baseline rendering remains pixel-identical.
- Add `30u` and all-3-LOD `pine_tree` assertions in `client/scenario_test.pmr`.
- Extend `content/render/atmosphere.json` (`sky.neutral_cloud_cover`, `sky.hill_snow_scale`, `seasons`, `weathers`, `precipitation`, `lightning`, `snow`).
- Extend `client/atmosphere.pmr` with structs, strict validators (including `summer`/`clear` identity checks, exact `-1` or `[0,1]` wetness sentinel, solar zenith cap, lightning cycle-decay bound, ordered snow thresholds), CLI parsers (`parse_season_token`, `parse_weather_token`), exact piecewise `height_fog_avg_density`, deterministic double-pulse `evaluate_lightning`, extended `Overrides` & `FrameAtmosphere`, and 5-stage `compose_frame` (using single continuous `atmo_time_s`).
- Update existing `compose_frame` caller in `client/stage.pmr` in the same commit so Step 2 builds cleanly without breakage (`B7`).
- Expand `client/atmosphere_test.pmr` with exhaustive positive & negative fixtures for every schema category, exact unset & `summer+clear` identity checks (including ToD-only & cloud-only Round 1 parity), Season × Weather interactions, height-fog 7-case analytical checks (`both_below`, `both_above`, `crossing_up`, `crossing_down`, `horizontal`, `near_horizontal`, `extreme_high`), lightning continuity/determinism/zero-scale checks, and forced `--snow-cover 0` / `--precip-scale` checks.
- Verify `mise run check` passes completely and commit.

## Step 3 — Full 6-Mode Shaders, Precipitation Pass, Renderer & CLI Wiring
- Update `SKY_FRAG`, `GROUND_FRAG`, `BLOCK_VERT`, `SHADOW_VERT`, `BLOCK_FRAG` in `client/shaders.pmr` per the 6-mode matrix (`B2`):
  - `SKY_FRAG`: weather horizon mist veiling, frosted ridges, localized backlit storm-cloud sheet lightning (including active `style_mode == 0` weather response).
  - `GROUND_FRAG`: dynamic seasonal ground palette, autumn fallen leaves, winter frost/snowdrifts with muddy wheel ruts & sparkle, `rain_soak`-gated low-hollow puddles & animated concentric raindrop ripples (`gritty_lowfi`), common snow overlay across all 6 modes, and piecewise analytical height-fog.
  - `BLOCK_FRAG`: `Surface.Evergreen` vs `Surface.Foliage` seasonal palettes across all 6 modes, exhaustive 31-surface snow classification with local/seed-locked breakup on figures and world-space drift on static architecture, strict wet/rain-soak/snow precedence, and piecewise analytical height-fog.
  - `PRECIP_VERT` + `PRECIP_FRAG`: GPU-procedural dual-shell overlapping camera-anchored wrapped volume, non-degenerate projected rain billboarding, fluttering snowflakes, bounded top-N vertex point-light illumination, and height/distance fog fade.
- Update `client/render.pmr`: compile & leak-free cleanup of `precip_program`; `req_uniform` checks across all dynamic and Round 1/Round 2 config uniforms on all 6 programs; unified per-frame `effective_wind_scale` upload (`I1`); Pass 2d strict `COLOR_ATTACHMENT0`-only + `blend_func_separate(SRC_ALPHA, ONE_MINUS_SRC_ALPHA, ZERO, ONE)` state isolation and full restore before `resolve()` (skipped when `precip_count == 0`).
- Update `client/stage.pmr` (weather/season/precip bench logging when active) and `client/main.pmr` (strict finite-checked `--season`, `--weather`, `--snow-cover`, `--precip-scale`, `--lightning-scale` flags).
- Verify `mise run check`, `mise run build:client-release`, and live RTX 3080 Ti GPU smoke tests across **all 6 visual styles** (`baseline`, `painted_diorama`, `crisp_voxel`, `ink_banner`, `gritty_lowfi`, `heraldic_pastel`) with zero `MissingUniform` and zero GL errors, plus consecutive active/inactive Pass 2d frames and zero-diff unset parity against `main` (`51de02b`) across all 6 modes + pine scene + `gritty_dark_iron`! Commit.

## Step 4 — Study Scenario, Visual Self-Audit & Tuning
- Author `content/render/scenarios/weather_study.json` and `content/render/cameras/weather_study.json`; add validation coverage in `client/scenario_test.pmr`.
- Capture and visually inspect via `read_file` the full interaction matrix (`I10`):
  - All 4 Seasons (`spring`, `summer`, `autumn`, `winter`) on `weather_study` & `terrain_showcase`
  - All 7 Weathers (`clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`)
  - Key cross-combinations: `winter + heavy_rain` (slush + exposed ruts), `summer + heavy_snow`, `midnight + heavy_snow`, `midnight + storm` (flash peak & trough + `--night-floor`), `dawn + mist`, `autumn + evening`, `--wind-scale 0` (vertical rain), moving-camera `terrain_showcase` (world-locked wrapping & near-lens stability), and `ink_banner` outline + UI marker preservation.
- Tune content values in `content/render/atmosphere.json` (and any shader polish) based on visual inspection; commit.

## Step 5 — Mandatory Implementation Review (`6.3-astra medium`)
- Generate full diff against `main` (`51de02b`) and evidence summary in `/scratch/agent2/horse-and-sword/weather-tod-r2-reviews/`.
- Run `/agent-herder` review (`openai-codex/gpt-6.3-astra`, `--thinking medium`, read-only tools) and resolve ALL valid Blocking, Important, and Minor findings until `APPROVED`.
- Re-verify `mise run check`, `reuse lint`, `mise run build:client-release`, and live 6-style GPU smoke checks.

## Step 6 — 3-Repeat Interleaved `gpc21` Benchmarks, Exact Parity & Media Capture (`I9`, `I10`)
- Build release binaries for `main` (`51de02b`) and `weather-tod-r2`.
- Verify **zero differing pixels** (lossless pixel hash & diff count == 0) for unset default vs `main` across all 6 styles, pine-containing `tod_hamlet`, and `gritty_dark_iron`, plus explicit `--season summer --weather clear` vs unset.
- Verify `p_pose_pose` stack/code size vs `main` (unchanged hot path).
- Run 3-repeat interleaved headless RTX 3080 Ti benchmarks (`1920×1080`, 4× MSAA, zero culling):
  1. `render_bench` tiered & `--detail full` (unset parity vs `main`)
  2. `gfx_bench_5k` tiered (unset parity vs `main`)
  3. `gfx_bench_5k_night` tiered (`--tod midnight`, 24 active lights): `clear`, `heavy_rain`, `storm`, `winter + heavy_snow`, `winter + heavy_rain`, plus `--precip-scale 0` paired deltas
  4. `gfx_bench_5k_night --detail full` (120k blocks + 24 lights): `clear`, `heavy_rain`, `storm`, `winter + heavy_snow`, `winter + heavy_rain`, plus `--precip-scale 0` deltas and a max-particle (`--precip-scale 2.5`) stress run.
- Capture and visually inspect all final 1080p `.webp` stills, comparison grids, and 30 fps `.mp4` clips.

## Step 7 — Audited Dert Review Sheet & Handoff
- Stage assets + raw `bench-gpc21.txt` under `/opt/coding/share/horse-and-sword/weather-tod-r2/`, draft `weather-tod-r2.ask.json`, and run independent audit via `/agent-herder` (`openai-codex/gpt-6.3-astra`, `--thinking medium`).
- Address all Must-Fix findings, attach `"reviewed"` with matching `dert digest`, confirm `dert check` reports sound with zero warnings, arm `dert watch`, update Visual Notebook to **Studying**, push branch & dert shelf, and hand the dert links to the owner.
