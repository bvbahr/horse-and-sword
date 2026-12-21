---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-21
success_criteria:
  - Content-driven Season presets (spring, summer, autumn, winter) and Weather presets (clear, mist, light_rain, heavy_rain, light_snow, heavy_snow, storm) live in content/render/atmosphere.json and preserve clear dry summer/midday gritty_lowfi when unset (D-IXVTAKKSGLMVXCRF, D-V7NZ7OSX5GAO4YUZ).
  - Ground, foliage, and rigid-block materials respond cleanly to seasons (spring fresh greens, summer baseline, autumn warm ochre/russet foliage and drier grass, winter snow-dusted ground/roofs/shoulders and muted frost palette) and weather (mist/fog bands, rain wetness/specular sheen/puddles/darkened cloth, snow accumulation, distant storm lightning pulses).
  - Precipitation rendering (falling rain streaks and drifting snowflakes, wind-angled from the shared wind field, fading smoothly with distance) reads clearly at 30 fps and stays well inside the 5,000-agent 60 fps gpc21 budget.
  - Both plan+design and implementation are reviewed via agent-herder using 6.3-astra at medium effort, with all valid findings addressed.
  - mise run check passes, 5,000-agent benchmarks stay well inside the 60 fps gpc21 budget, and an audited dert review sheet with stills and 30 fps clips is published.
---

# task/weather-tod-r2

## Purpose
Explore Round 2 of Weather & Time of Day (visual notebook) on top of Round 1 (`D-QWB453AEFXYCXAID`): orthogonal content-driven **Seasons** (`spring`, `summer`, `autumn`, `winter`) and **Weather / Precipitation** (`clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`) spanning terrain/foliage/rigid-block material response, valley height-fog, wet-ground rain puddles with animated ripples, snow accumulation, wind-coupled 3D depth-tested GPU precipitation (rain streaks and snowflakes lit by local point lights), and deterministic distant storm lightning.

## Scope
In:
- `content/render/atmosphere.json` + `client/atmosphere.pmr` + `client/atmosphere_test.pmr`: content-driven `seasons` (4 required presets), `weathers` (7 required presets), `precipitation`, `lightning`, and `snow` material sections; extended Stage 3 & Stage 4 `compose_frame` preserving exact baseline parity when unset; deterministic double-pulse storm lightning evaluator and comprehensive positive/negative validation tests.
- `client/bodies.pmr` + `content/render/bodies.json`: explicit `Surface.Evergreen` (`30u`, `"evergreen"`) assigned to `pine_tree` across all 3 LOD tiers so evergreen conifers stay deep pine green in autumn and frost-dusted green under snow in winter while deciduous `Surface.Foliage` (`oak_tree`, `birch_tree`, `bush`) shifts to spring buds, autumn ochre/russet/gold, and wintry frosted marcescent crowns.
- `client/shaders.pmr` + `client/render.pmr` + `client/stage.pmr` + `client/main.pmr`:
  - `SKY_FRAG`: weather horizon mist veiling (`sky_haze`), snow-frosted distant ridges, and localized backlit storm-cloud sheet lightning glow.
  - `GROUND_FRAG`: dynamic seasonal ground palette (`ground_a`/`ground_b`/`ground_dirt`), autumn fallen-leaf dappling, winter frost desaturation and drifting snow accumulation (preserving steep slate outcrops and muddy wheel-rut tracks), expanded rain puddles in road ruts + flat low hollows with animated raindrop ripple rings, and analytical height-hugging valley mist integration.
  - `BLOCK_VERT` / `SHADOW_VERT` / `BLOCK_FRAG`: `Surface.Evergreen` wind & shading support, per-frame weather `wind_mul` scaling of GPU foliage/banner/standard/flame motion, seasonal deciduous/evergreen foliage palettes, rain-soak porous material darkening & wet sheen (strictly `0.0` in clear baseline), snow accumulation across roofs/foliage/stone/wood and restrained shoulder/helmet dusting on figures (excluding faces/flames/windows/markers), and shared analytical height-fog integration.
  - New `PRECIP_VERT` + `PRECIP_FRAG` pass (Pass 2d inside MSAA HDR scene pass, depth-tested against scene depth, writing ONLY `COLOR_ATTACHMENT0` RGB with alpha preserved via `blend_func_separate(SRC_ALPHA, ONE_MINUS_SRC_ALPHA, ZERO, ONE)` so `out_gbuf` and marker alpha stay untouched): zero-VBO GPU-procedural 3D camera-anchored dual-shell wrapped volume of wind-angled rain streaks and fluttering snowflakes lit by ambient/key AND per-particle local point lights; completely skipped (`0` draw calls) when inactive.
  - Validated CLI overrides: `--season`, `--weather`, `--snow-cover`, `--precip-scale`, `--lightning-scale` (strict unset vs active distinction).
- Study scenario (`weather_study` + `cameras/weather_study.json`), `client/scenario_test.pmr` coverage, 3-repeat interleaved 5,000-agent `gpc21` benchmarks (default parity + heavy rain/snow/storm + combined 5k midnight storm with 24 active point lights), visual stills & 30 fps clips, and audited dert review sheet (`weather-tod-r2.ask.json`).

Out:
- Changing melee combat poses, combat rules, or `pose::Instance` (60 bytes) / `pose::Part` layout (`L-Q6YLI5KWYQJF77DR`).
- Indoor roof-occlusion rain masks / interior volumes, snow footprints / dynamic terrain deformation, or audio/thunder synthesis.
- Campaign-map seasonal calendar simulation rules (visual layer only; campaign hooks plug into `Season` / `Weather` names later).

## Context & constraints
- Branched from merged `main` (`51de02b`, containing Round 1 `D-QWB453AEFXYCXAID`) in isolated worktree `/scratch/agent2/horse-and-sword/weather-tod-r2`.
- Cornerstones & decisions: `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms), `D-V7NZ7OSX5GAO4YUZ` (atmosphere/weather orthogonal to styles; clear dry midday baseline), `D-ZH3RZGOSY5JDPI3L` (`gritty_lowfi` locked direction), `D-2LJ2I6WHLDORPTKO` (rigid block art), `D-QWB453AEFXYCXAID` (Round 1 5-stage `FrameAtmosphere` and 24-light budget).
- Performance learnings: `L-2ZNWEEULIXXER4L7` (5k GPU budget on `gpc21`), `L-Q6YLI5KWYQJF77DR` (compact `pose()` stack, unchanged 60-byte `pose::Instance`, hoisted CPU shader invariants).
- Mandatory reviewer: `agent-herder` with `openai-codex/gpt-6.3-astra` at `medium` thinking effort for BOTH Plan+Design AND Implementation reviews (and independent sheet audit).

### Origin
Promoted from backlog: `B-OX2MOXNFG4DNOILB` Weather and time-of-day Round 2: seasons and weather precipitation.

## Next
Execute Step 2: add `Surface.Evergreen`, extend `content/render/atmosphere.json` and `client/atmosphere.pmr` with validated Round 2 seasons/weathers/precipitation/lightning/snow schemas and 5-stage `compose_frame`, update neutral shader foliage & `stage.pmr` caller, and pass full `mise run check`.

## Evidence
- Branched `weather-tod-r2` from `51de02b` and initialized `task/weather-tod-r2` (`U-RN6WJNORQVGA657F`) from `B-OX2MOXNFG4DNOILB` with `DESIGN.md` and `PLAN.md` (`794d83d`).
- Plan & Design Review completed via `agent-herder` (`horse-and-sword.review-design`, gen `01MABXXWMD6BZ803ZW037CHZSV`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): addressed all 7 Blocking (`B1–B7`), 10 Important (`I1–I10`), and 4 Minor (`M1–M4`) findings in revised `DESIGN.md` and `PLAN.md` (shared `is_foliage` parity for `Surface.Evergreen`, 6-mode style weather matrix, exact piecewise analytical height-fog integral, separated raw evaluation vs override resolution before applying snow/lightning, `gritty_dark_iron` and Round 1 identity guards, strict load-time schema validation + `summer`/`clear` neutral checks, independently green Step 2 commit, unified capped `effective_wind_scale`, non-degenerate projected rain billboarding, exhaustive 31-surface snow classes with figure-local noise, top-N vertex point lights, and matched full-detail snow/storm benchmark matrix).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
