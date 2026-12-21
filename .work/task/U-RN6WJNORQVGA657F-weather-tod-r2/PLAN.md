# PLAN — Weather & Time of Day Round 2: Seasons & Weather/Precipitation (`U-RN6WJNORQVGA657F`)

## Step 1 — Plan + Design Review (Mandatory `6.3-astra medium`)
- Commit `STATE.md`, `DESIGN.md`, and `PLAN.md` on `weather-tod-r2`.
- Run `/agent-herder` review (`openai-codex/gpt-6.3-astra`, `--thinking medium`, read-only tools) of `DESIGN.md` & `PLAN.md`.
- Incorporate all valid Blocking, Important, and Minor findings into `DESIGN.md` & `PLAN.md`, then transition `U-RN6WJNORQVGA657F` to `execute`.

## Step 2 — Content Schema, `Surface.Evergreen`, and CPU Composition
- Add `Surface.Evergreen` (`30u`, `"evergreen"`) to `client/bodies.pmr` and assign `"surface": "evergreen"` to `pine_tree` across all 3 LOD tiers in `content/render/bodies.json`.
- Extend `content/render/atmosphere.json` with validated `seasons` (4 required), `weathers` (7 required), `precipitation`, `lightning`, and `snow` sections.
- Extend `client/atmosphere.pmr` with structs, strict parsers/validators, CLI token parsers (`parse_season_token`, `parse_weather_token`), deterministic `evaluate_lightning`, extended `Overrides` & `FrameAtmosphere`, and 5-stage `compose_frame` preserving exact baseline parity when unset.
- Expand `client/atmosphere_test.pmr` with positive & negative schema tests, unset/summer+clear identity checks, Season × Weather interaction tests (winter+clear, winter+heavy_rain slush melt, summer+heavy_snow, star occlusion, wind scaling), lightning double-pulse continuity & determinism tests, and `--snow-cover` / `--precip-scale` / `--lightning-scale` override tests.
- Run `mise run check` and commit.

## Step 3 — Shaders, Renderer, Precipitation Pass, Stage & CLI Wiring
- Update `SHADOW_VERT` and `BLOCK_VERT` in `client/shaders.pmr` for `Surface.Evergreen` (`30u`) wind sway/rustle.
- Update `SKY_FRAG` (horizon mist veiling, frosted hills, backlit storm-cloud sheet lightning).
- Update `GROUND_FRAG` (dynamic seasonal ground palette, autumn fallen leaves, winter frost & drifting snow with muddy road ruts, expanded low-hollow rain puddles + animated concentric raindrop ripples, analytical height-fog).
- Update `BLOCK_FRAG` (`Surface.Evergreen` vs `Surface.Foliage` seasonal spring/autumn/winter rendering, porous rain-soak darkening & wet sheen, snow accumulation on roofs/foliage/stone/restrained figure tops, analytical height-fog).
- Author `PRECIP_VERT` and `PRECIP_FRAG` (GPU-procedural dual-shell 3D wrapped volume of wind-angled rain streaks & fluttering snowflakes with per-vertex local point-light illumination).
- Update `client/render.pmr`: compile/cleanup `precip_program`, validate ALL active uniforms via `req_uniform`, upload per-frame scaled wind & Round 2 uniforms, execute Pass 2d with strict `COLOR_ATTACHMENT0`-only + `blend_func_separate(SRC_ALPHA, ONE_MINUS_SRC_ALPHA, ZERO, ONE)` state isolation (skipped cleanly when `precip_count == 0`).
- Update `client/stage.pmr` (pass `atmo_time_s` into `compose_frame`, print weather/season/precip bench summary when active) and `client/main.pmr` (add validated `--season`, `--weather`, `--snow-cover`, `--precip-scale`, `--lightning-scale`).
- Verify `mise run check`, `mise run build:client-release`, and live RTX 3080 Ti headless GPU smoke tests across `gritty_lowfi`, `ink_banner`, and `baseline` (zero `MissingUniform`, zero GL errors). Commit.

## Step 4 — Study Scenario, Visual Self-Audit & Tuning
- Author `content/render/scenarios/weather_study.json` + `content/render/cameras/weather_study.json` and add validation/coverage in `client/scenario_test.pmr`.
- Render exploratory stills & clips across all 4 Seasons, all 7 Weathers, and Season × Time-of-Day hero combinations (`weather_study`, `tod_hamlet`, `terrain_showcase`); inspect every image with `read_file` and tune `content/render/atmosphere.json` / shaders until silhouettes, heraldry, snow/puddle materials, mist depth, and precipitation density read crisply at both still and 30 fps motion. Commit.

## Step 5 — Mandatory Implementation Review (`6.3-astra medium`)
- Generate full diff against `main` (`51de02b`) + test/build/smoke summary in `/scratch/agent2/horse-and-sword/weather-tod-r2-reviews/`.
- Run `/agent-herder` review (`openai-codex/gpt-6.3-astra`, `--thinking medium`, read-only tools) and resolve ALL valid Blocking, Important, and Minor findings until `APPROVED`.
- Re-verify `mise run check`, `reuse lint`, `mise run build:client-release`, and live multi-style GPU smoke tests.

## Step 6 — 3-Repeat Interleaved `gpc21` Benchmarks & Render Capture
- Build release binaries for `main` (`51de02b`) and `weather-tod-r2`.
- Run 3-repeat interleaved headless RTX 3080 Ti benchmarks (`1920×1080`, 4× MSAA):
  1. `render_bench` tiered & `--detail full` (unset default parity vs `main`)
  2. `gfx_bench_5k` tiered (unset default parity vs `main`)
  3. `gfx_bench_5k_night` tiered (`--tod midnight`, 24 active lights): clear vs `--weather heavy_rain` vs `--weather heavy_snow` vs `--weather storm` (plus `--precip-scale 0` isolation delta!)
  4. `gfx_bench_5k_night --detail full` (`--tod midnight --weather storm`, worst-case 120k blocks + 24 lights + 6,000 rain particles + wet puddles + lightning)
- Measure default unset pixel parity RMSE vs `main` (`render_bench`, `art_showcase`) and `p_pose_pose` stack/code delta.
- Capture and visually inspect all final 1080p `.webp` stills, comparison grids, and 30 fps `.mp4` clips (seasons 4-up, weather 7-way, winter/rain close-ups, 30 fps rain/snow/storm-lightning/mist clips, Season × ToD hero shots, 5k tactical storm/blizzard readability).

## Step 7 — Audited Dert Review Sheet & Handoff
- Stage assets + raw `bench-gpc21.txt` under `/opt/coding/share/horse-and-sword/weather-tod-r2/`, draft `weather-tod-r2.ask.json`, and run an independent sheet audit via `/agent-herder` (`openai-codex/gpt-6.3-astra`, `--thinking medium`).
- Resolve any Must-Fix findings, attach `"reviewed"` with matching `dert digest`, confirm `dert check` reports sound with zero warnings, arm `dert watch`, update Visual Notebook to **Studying**, push branch & dert shelf, and hand the dert links to the owner.
