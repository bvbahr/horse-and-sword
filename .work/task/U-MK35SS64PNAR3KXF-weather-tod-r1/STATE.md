---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-21
success_criteria:
  - Content-driven Time-of-Day presets and continuous 24h cyclic interpolation in content/render/atmosphere.json preserve clear dry gritty_lowfi midday as default and remain orthogonal to art styles (D-IXVTAKKSGLMVXCRF, D-V7NZ7OSX5GAO4YUZ).
  - Dynamic sky (variable cloud cover, sun/moon discs, horizon twilight band, subtle starfield) and automatic dusk/night hearth window warmth work cleanly across all 6 time beats and live 24h playback.
  - Immobile lights (campfires, braziers, lantern posts) and carried lights (moving/idling torch-bearers) emit bounded flickering warm point lights on ground and rigid blocks with zero overhead when inactive.
  - Both plan+design and implementation are reviewed via agent-herder using 6.3-astra at medium effort, with all valid findings addressed.
  - mise run check passes, 5,000-agent render_bench and gfx_bench_5k stay well inside the 60 fps gpc21 budget, and a verified dert review sheet with stills and 30 fps clips is published.
---

# task/weather-tod-r1

## Purpose
Explore Round 1 of Weather & Time of Day (visual notebook): an orthogonal content-driven Time-of-Day atmosphere layer (Dawn, Midday, Afternoon, Evening, Dusk, Midnight + smooth 24h cycle, variable cloud cover, moon/stars, dusk/night hearth window warmth) plus a bounded dynamic local point-light spike covering both immobile emitters (campfires, fire braziers, lantern posts) and carried emitters (walking/idling torch-bearers).

## Scope
In:
- `content/render/atmosphere.json` + `client/atmosphere.pmr` + `client/atmosphere_test.pmr`: 5-stage orthogonal atmosphere composition, solar/lunar arcs with true zero-visibility twilight handoff, cyclic 24h interpolation, content-driven sky/window/flame/light tuning, and deterministic bounded top-N `LightSelector` with temporal hysteresis and CPU flicker.
- `client/bodies.pmr`, `content/render/bodies.json`, `client/pose.pmr`, `client/pose_test.pmr`: explicit surfaces (`flame`, `lantern`, `opening`, `window_hearth`), optional `"light"` emitter profile validated across all LOD tiers, immobile props (`campfire_hearth` updated, `iron_brazier`, `lantern_post`), carried units (`torchbearer`, `rider_torchbearer` + `horse_torchbearer`), and zero-bloat sparse `Carried.emitters` collection leaving `pose::Part` and 60-byte `pose::Instance` untouched.
- `client/shaders.pmr`, `client/render.pmr`, `client/stage.pmr`, `client/main.pmr`: dynamic atmosphere uniforms, separated celestial/key directions, texel-stabilized widened `light_matrix`, variable cloud cover + sun/moon/starfield, LOD-invariant dusk/night `Surface.Window` hearth warmth, shadow-excluded `Surface.Flame`, bounded 24-light PBR/ground loops, continuous presentation clock, and unset-aware CLI overrides (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`).
- Study scenarios (`tod_hamlet`, `tod_lights_closeup`), reproducible 5,000-agent active-light benchmark fixture (`gfx_bench_5k_night`), 5-workload `gpc21` benchmarks, and dert review sheet (`weather-tod-r1.ask.json`).

Out:
- Round 2 Seasons (Spring/Summer/Autumn/Winter) and Weather/Precipitation (Mist, Light/Heavy Rain, Snow, distant storm lightning) — deferred to follow-up task after Round 1 owner review.
- Interior lighting / per-room occlusion / point-light shadow cubemaps; first-person (`given.unseen`) carried torch attachment.
- Edits to melee combat poses (`content/render/poses.json`), fight rules, or existing fighter weapon rigs (avoiding active `s-chop-thrust` sibling work).

## Context & constraints
- Branched from `main` at `2315e46` in isolated worktree `/scratch/agent2/horse-and-sword/weather-tod-r1`.
- Cornerstones & decisions: `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms), `D-V7NZ7OSX5GAO4YUZ` (atmosphere orthogonal to styles; clear dry midday default), `D-ZH3RZGOSY5JDPI3L` (`gritty_lowfi` locked direction).
- Performance learnings: `L-2ZNWEEULIXXER4L7` (5k GPU budget on `gpc21`), `L-Q6YLI5KWYQJF77DR` (keep `pose()` stack compact, `Part` stride unchanged, and plain-part hot loop untouched; precompute shader frame-invariants on CPU).
- Mandatory reviewer: `agent-herder` with `openai-codex/gpt-6.3-astra` at `medium` thinking effort for BOTH plan+design AND implementation.

## Next
Verify compiled `p_pose_pose` code/stack size against `main` (`L-Q6YLI5KWYQJF77DR`) and run the mandatory `openai-codex/gpt-6.3-astra` (`medium`) Implementation Review via `agent-herder`, then address all valid findings before Step 6 captures and 5-workload `gpc21` benchmarks.

## Evidence
- Initialized `task/weather-tod-r1` (`U-MK35SS64PNAR3KXF`) with `DESIGN.md` and `PLAN.md` (`1816b1f`).
- Plan & Design Review completed via `agent-herder` (`horse-and-sword.review-design`, gen `01MAB32XMY0HCXXC2W50QJWEKV`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): addressed all 5 Blocking (B1–B5), 10 Important (I1–I10), and 4 Minor (M1–M4) findings in revised `DESIGN.md` and `PLAN.md` (`ba065b8`).
- Completed Step 2 (`6bdfcc3`): explicit surfaces (`Flame`, `Lantern`, `Opening`, `WindowHearth`) and optional `Block.light` in `client/bodies.pmr`; migrated building openings/hearth windows and added `iron_brazier`, `lantern_post`, `torchbearer`, `rider_torchbearer`, `horse_torchbearer`, and `campfire_hearth` emitters across all 3 LOD tiers in `content/render/bodies.json`; authored `content/render/atmosphere.json`, `client/atmosphere.pmr`, and `client/atmosphere_test.pmr`.
- Completed Step 3 (`916546c`): zero-bloat sparse `Carried.emitters` and outlined `collect_body_emitters` in `client/pose.pmr` keeping `pose::Instance` (60 bytes) and `pose::Part` layout/hot loops unchanged; added `Stub.emitters_most` in `client/stub.pmr`; added motion & LOD-invariance tests in `client/pose_test.pmr`. `mise run check` (60 passed, 0 failed) green.
- Completed Step 4 (`3db3226`): implemented dynamic atmosphere shaders (`SHADOW_VERT`, `SKY_FRAG`, `GROUND_FRAG`, `BLOCK_VERT`, `BLOCK_FRAG`, `POST_FRAG`) in `client/shaders.pmr`, cached uniform uploads and widened texel-snapped `light_matrix` in `client/render.pmr`, continuous presentation clock and `LightSelector` wiring + Bench active-light stats in `client/stage.pmr`, validated CLI overrides (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`) in `client/main.pmr`, and executable CPU/GLSL point-light contract test in `client/atmosphere_test.pmr`. Verified `mise run check` (61 passed, 0 failed), `mise run build:client-release`, and headless NVIDIA RTX 3080 Ti GPU smoke renders (`building_grammar` default, `midnight`, `dawn`) with zero GL errors.
- Added locked-camera study scenarios (`tod_hamlet`, `tod_lights_closeup`) and reproducible 5,000-agent active-light benchmark fixture (`gfx_bench_5k_night` with 40 emitters spanning campfires, braziers, lantern posts, foot & mounted torch-bearers) + `scenario_test.pmr` coverage; tuned moon peak elevation (`24 deg`), dawn/dusk/midnight ambient readability, and flame proportions based on visual inspection of rendered frames.

## Harvest
- [ ] backlog: Round 2 Weather & Seasons (Spring, Summer, Autumn, Winter; Clear, Mist, Light/Heavy Rain, Light/Heavy Snow + distant storm lightning) building on Round 1's 5-stage `FrameAtmosphere` boundary.
