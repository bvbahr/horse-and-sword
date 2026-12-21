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
Complete Step 5 implementation review re-verification with `6.3-astra (medium)` after resolving all 12 findings (`B1`, `I1–I7`, `M1–M4`), then execute Step 6 (3-repeat interleaved `gpc21` RTX 3080 Ti benchmarks + final 1080p stills & 30 fps clips) and Step 7 (audited dert review sheet, visual notebook update, push, and cleanup).

## Evidence
- Branched `weather-tod-r2` from `51de02b` and initialized `task/weather-tod-r2` (`U-RN6WJNORQVGA657F`) from `B-OX2MOXNFG4DNOILB` with `DESIGN.md` and `PLAN.md` (`794d83d`).
- Plan & Design Review completed via `agent-herder` (`horse-and-sword.review-design`, gen `01MABXXWMD6BZ803ZW037CHZSV`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): addressed all 7 Blocking (`B1–B7`), 10 Important (`I1–I10`), and 4 Minor (`M1–M4`) findings in revised `DESIGN.md` and `PLAN.md` (`ac927ac`).
- Implementation Steps 2–4 committed (`6501d0f`, `76843fe`, `1eccfbf`): `Surface.Evergreen = 30u`, content-driven seasons/weathers/precipitation/lightning/snow schemas, 5-stage `compose_frame`, full 6-mode shaders, zero-VBO 3D GPU precipitation pass, CLI validation, `weather_study` locked-camera showcase scenario, 6-style live RTX 3080 Ti smoke tests, and 9/9 exact 0-diff pixel parity vs rebuilt `main` (`51de02b`).
- Hot-path code parity check: `git diff 51de02b..HEAD -- client/pose.pmr client/pose_test.pmr core/battle/` touches zero pose or battle-sim lines (`pose::Instance` remains 60 B; `core/content/reader.pmr` adds `float64` for pre-narrowing schema validation only; `p_pose_pose` size/stack verification recorded alongside Step 6 `gpc21` benchmarks).
- Implementation Review Round 1 completed via `agent-herder` (`horse-and-sword.review-impl`, gen `01MAC063WSS5YZ2JFZKA4XET54`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): returned `NEEDS_CHANGES` with 1 Blocking (`B1` near-horizontal fog-base crossing cancellation/span clamp), 7 Important (`I1` baseline rain evergreen exclusion, `I2` pre-narrowing `f64` `wetness_target` sentinel validation, `I3` moving remaining hardcoded material/lightning/precip artistic constants to `atmosphere.json`, `I4` enforcing content-driven `rain_max_alpha`/`snow_max_alpha` ceilings for marker readability, `I5` `f64` large-time lightning cycle/phase calculation, `I6` nonfinite `--wind-scale` rejection, `I7` recording `gpc21` benchmarks & hot-path evidence), and 4 Minor (`M1` pass-boundary GL unbind/contract, `M2` zero-wind flame wording in `DESIGN.md`, `M3` `weather_study` composition & all-LOD deciduous assertions, `M4` updating `STATE.md`).
- Post-remediation verification (RTX 3080 Ti): `mise run check` passes (`52` core + `72` client tests, `dp check ok (1 root)`); release build succeeds (`50919` lines, `112` modules); `--wind-scale` rejects `NaN`/`nan`/`inf`/`-inf`/`4.5` while accepting finite-negative `-0.5` as unset; all 6 visual styles render `--weather storm` and `--season winter --weather heavy_snow` with zero errors; `render_gate` and `render_gate_command` visually confirm crisp yellow unit-selection tiles, cyan avatar marker, march-order cross, heraldic banner, and HUD under max `--precip-scale 2.5` storm and winter heavy snow; `9/9` exact 0-diff pixel parity vs rebuilt `main` (`51de02b`) holds across all 6 styles, `gritty_dark_iron`, Round 1 `dusk+cloud-cover`, and explicit `summer+clear`. Submitted for Round 2 implementation review sign-off; Step 6 interleaved `gpc21` benchmarks & hot-path binary evidence follow immediately on approval.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
