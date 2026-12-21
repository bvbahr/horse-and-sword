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
Run follow-up `6.3-astra medium` confirmation on the implementation review fix commit, capture & visually inspect all Step 6 stills/clips, run 3-repeat interleaved 5-workload `gpc21` benchmarks, and publish the verified dert review sheet.

## Evidence
- Initialized `task/weather-tod-r1` (`U-MK35SS64PNAR3KXF`) with `DESIGN.md` and `PLAN.md` (`1816b1f`).
- Plan & Design Review completed via `agent-herder` (`horse-and-sword.review-design`, gen `01MAB32XMY0HCXXC2W50QJWEKV`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): addressed all 5 Blocking (B1–B5), 10 Important (I1–I10), and 4 Minor (M1–M4) findings in revised `DESIGN.md` and `PLAN.md` (`ba065b8`).
- Completed Step 2 (`6bdfcc3`): explicit surfaces (`Flame`, `Lantern`, `Opening`, `WindowHearth`) and optional `Block.light` in `client/bodies.pmr`; migrated building openings/hearth windows and added `iron_brazier`, `lantern_post`, `torchbearer`, `rider_torchbearer`, `horse_torchbearer`, and `campfire_hearth` emitters across all 3 LOD tiers in `content/render/bodies.json`; authored `content/render/atmosphere.json`, `client/atmosphere.pmr`, and `client/atmosphere_test.pmr`.
- Completed Step 3 (`916546c`): zero-bloat sparse `Carried.emitters` and outlined `collect_body_emitters` in `client/pose.pmr` keeping `pose::Instance` (60 bytes) and `pose::Part` layout/hot loops unchanged; added `Stub.emitters_most` in `client/stub.pmr`; added motion & LOD-invariance tests in `client/pose_test.pmr`. `mise run check` (60 passed, 0 failed) green.
- Completed Step 4 (`3db3226`): implemented dynamic atmosphere shaders (`SHADOW_VERT`, `SKY_FRAG`, `GROUND_FRAG`, `BLOCK_VERT`, `BLOCK_FRAG`, `POST_FRAG`) in `client/shaders.pmr`, cached uniform uploads and widened texel-snapped `light_matrix` in `client/render.pmr`, continuous presentation clock and `LightSelector` wiring + Bench active-light stats in `client/stage.pmr`, validated CLI overrides (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`) in `client/main.pmr`, and executable CPU/GLSL point-light contract test in `client/atmosphere_test.pmr`. Verified `mise run check` (61 passed, 0 failed), `mise run build:client-release`, and headless NVIDIA RTX 3080 Ti GPU smoke renders (`building_grammar` default, `midnight`, `dawn`) with zero GL errors.
- Added locked-camera study scenarios (`tod_hamlet`, `tod_lights_closeup`) and reproducible 5,000-agent active-light benchmark fixture (`gfx_bench_5k_night` with 40 emitters spanning campfires, braziers, lantern posts, foot & mounted torch-bearers) + `scenario_test.pmr` coverage; tuned moon peak elevation (`24 deg`), dawn/dusk/midnight ambient readability, and flame proportions based on visual inspection of rendered frames (`94910b5`).
- Implementation Review completed via `agent-herder` (`horse-and-sword.review-impl`, gen `01MAB59QYNS5YG8EC7E2KB1ZRH`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`): addressed ALL 3 Blocking (B1–B3), 9 Important (I1–I9), and 6 Minor findings:
  - B1: strict total ordering `(a_score > b_score, a_id < b_id)` in `ranks_before` + 6-permutation near-equal 3-candidate chain tests across `max_active = 1, 2` (fresh & hysteresis).
  - B2: fixed reversed-edge `smoothstep`, signed `pow(..., 2.0)` in `sample_gritty_env`, and clamped `dot` before `pow(1 - x, ...)` across all modified lighting/wet-ground/material paths.
  - B3: sparse `Carried.windows` + `tag_body_windows` packing LOD-/translation-/rotation-/motion-invariant per-pane seed into `meta` byte 2 (preserving 60-byte `Instance` and `Part` stride) + `sway_m: 0.0` on study scenarios + regression test across `hamlet_cottage`, `town_hall`, `townhouse_jettied`.
  - I1–I8: dedicated `gfx_bench_5k_night` camera verified across all 9 keys (`eligible >= 32`, `count == 24`); continuous `atmo_time_s` uniform across sky/flame/window/ember/lantern shaders; base-pinned world-up corrected flame deformation with zero wind lean when disabled; $C^1$ 24h periodic lunar azimuth; strict `[0, 24)` validation, 6-beat preset allowlist, `>= 0.001 h` keyframe gap, and `0.5..2.0` `--night-floor`; combined ground local-light radiance clamp; `req_uniform` active-uniform validation across all 5 programs and removal of unused ground `cel_bands`; woodcut/cel twilight ambient blending & neutral `0.775` cloth grazing; all 6 Minor items fixed (removed unused `Atmosphere.empty`, full lead mask + `night_warmth`-scaled hearth flicker, non-parallel solar disc axis, Tier 2 flames/idle tags, split `pose_ns` vs `atmo+select` timing, emitter-centre `cull_distance_m`).
  - I9: expanded `atmosphere_test.pmr`, `pose_test.pmr`, and `scenario_test.pmr` with synthetic negative fixtures asserting exact error messages, `tod_cycle_s` / `lunar.peak_hour = 12.0` continuity, cull/fade/eviction/flicker bounds, authored-binding emitter lookup, and 9-key `gfx_bench_5k_night` saturation checks.
- Verified `mise run check` (62 passed, 0 failed), `reuse lint` (598/598), `mise run build:client-release`, live NVIDIA RTX 3080 Ti GPU smoke tests across `gritty_lowfi`, `ink_banner`, and `baseline` (zero `MissingUniform`, zero GL errors), and `p_pose_pose` code/stack check vs `main` (`0x49bb` vs `0x4521`, stack `0x2008` vs `0x1fa8`, +96 B / +1.2%).
- Follow-up implementation reviews (`horse-and-sword.review-impl-v2` gen `01MAB6FFMAVAC75F1T1HZKTX85` & `review-impl-v3` gen `01MAB6Y3BV6HTRYEQ6J1GWJC5G`, `openai-codex/gpt-6.3-astra`, `--thinking medium`) confirmed 17/18 findings resolved and flagged remaining inherited reversed `smoothstep` and signed `pow(..., 2.0)` calls under B2 (`client/shaders.pmr:554-719,3583`); cleaned all remaining reversed `smoothstep` (including variable-edge `mud_height_m` mud splatter) and signed `pow` hazards across `GROUND_FRAG`, `BLOCK_FRAG` lighting/mud/wet-sole/rim, and `POST_FRAG`.

## Harvest
- [ ] backlog: Round 2 Weather & Seasons (Spring, Summer, Autumn, Winter; Clear, Mist, Light/Heavy Rain, Light/Heavy Snow + distant storm lightning) building on Round 1's 5-stage `FrameAtmosphere` boundary.
