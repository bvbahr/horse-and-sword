---
phase: finalize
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
Close `U-MK35SS64PNAR3KXF`, merge `weather-tod-r1` to `main`, mark the dert sheet applied, and open Round 2 (`B-OX2MOXNFG4DNOILB`).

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
- Follow-up implementation reviews (`horse-and-sword.review-impl-v2` gen `01MAB6FFMAVAC75F1T1HZKTX85` & `review-impl-v3` gen `01MAB6Y3BV6HTRYEQ6J1GWJC5G`, `openai-codex/gpt-6.3-astra`, `--thinking medium`) confirmed 17/18 findings resolved and flagged remaining inherited reversed `smoothstep` and signed `pow(..., 2.0)` calls under B2 (`client/shaders.pmr:554-719,3583`); cleaned all remaining reversed `smoothstep` (including variable-edge `mud_height_m` mud splatter) and signed `pow` hazards across `GROUND_FRAG`, `BLOCK_FRAG` lighting/mud/wet-sole/rim, and `POST_FRAG` (`b17ec3b`, `2f1ed9c`).
- Final implementation confirmation (`horse-and-sword.review-impl-v4`, gen `01MAB719VNJPPXW8WHD3V3G8CJ`, verified `came up on: openai-codex/gpt-6.3-astra`, `--thinking medium`) returned **`APPROVED`** with all 18/18 original findings resolved.
- Captured and visually inspected (via `read_file`) all Round 1 stills and 30 fps MP4 clips (`tod-6beats-grid.webp`, 6 individual 1080p beat stills, `tod-24h-cycle.mp4`, `tod-clouds-strip.webp`, `tod-nightfloor-strip.webp`, `tod-tactical-5k-midnight.webp`, `tod-lights-off.webp` / `tod-lights-on.webp`, `tod-lights-closeup.mp4`, `diag-twilight-handoff.webp`, `diag-sanity-grid.webp`, `diag-5k-night-pan.webp`); default `--tod` unset parity vs `main` measured RMSE `0.98` / mean abs `0.08` on `render_bench` and RMSE `6.23` / mean abs `0.96` on `art_showcase`.
- 3-repeat interleaved headless `gpc21` benchmarks (`NVIDIA GeForce RTX 3080 Ti`, `1920x1080`, 4x MSAA, zero culling; `main` `79e388a` vs `weather-tod-r1` `2f1ed9c`; raw log `http://10.11.1.21:8766/_/s/7eysy4eec5`, `gpc21:/opt/coding/share/horse-and-sword/weather-tod-r1/bench-gpc21.txt`; medians in ms and raw fps, p50 / p99):
  - `render_bench` tiered (`--tod` unset, 5k agents): `main` `1.06 / 4.41 ms` (`943 / 227 fps`, GPU `1.04 / 2.34`) vs branch `1.10 / 4.51 ms` (`911 / 222 fps`, GPU `1.08 / 2.37`).
  - `render_bench --detail full` (5k agents, 116k blocks): `main` `6.54 / 9.54 ms` (`153 / 105 fps`, GPU `4.13 / 5.16`) vs branch `6.64 / 9.73 ms` (`151 / 103 fps`, GPU `4.15 / 5.13`).
  - `gfx_bench_5k` tiered (`--tod` unset, 5k bodies): `main` `2.55 / 4.70 ms` (`393 / 213 fps`, GPU `2.12 / 3.25`) vs branch `2.56 / 4.65 ms` (`391 / 215 fps`, GPU `2.15 / 3.28`).
  - `gfx_bench_5k_night` tiered (`--tod midnight`, 5k bodies, 40 raw emitters, cap 24): `--lights-scale 0` (`0/0` active/eligible) `3.19 / 6.23 ms` (`313 / 161 fps`, GPU `2.54 / 3.26`, `atmo+select` `0.001 ms`) vs `--lights-scale 1` (`24/24` active every frame, `31–40` eligible) `3.28 / 6.19 ms` (`304 / 161 fps`, GPU `2.71 / 3.69`, `atmo+select` `0.007 ms`) -> isolated 24-light GPU delta `+0.17 ms` p50 / `+0.43 ms` p99.
  - `gfx_bench_5k_night --detail full` (all 5k bodies / 120,928 blocks in Tier 0 + `24/24` active lights): `5.62 / 9.99 ms` (`178 / 100 fps`, GPU `4.62 / 6.21 ms`), median frame p99 well inside the `16.67 ms` 60 fps budget.
- Independent review-sheet audit (`horse-and-sword.audit-sheet`, gen `01MAB7PK3D1CR4KFM00N9AEPEA`, `openai-codex/gpt-6.3-astra`, `--thinking medium`) surfaced 6 Must-Fix findings (regenerated `tod-6beats-grid.webp` timestamps, fixed West/East faction colours, clarified stationary vs walking close-up torch-bearers, switched summary to raw median FPS, decoupled `hearth-windows` question, tempered claims); final confirmation returned **`SOUND`** (`http://10.11.1.21:8766/_/s/gzcpryt2vp`, digest `31f267f7ee817728`).
- Published verified dert review sheet (`dert check`: sound, zero warnings) at `http://10.11.1.21:8766/_/s/acxr7fu6os` and updated Visual Notebook to **Studying** (`http://10.11.1.21:8766/_/s/zgsitmb6ju`).
- Owner answered all 6 questions on `weather-tod-r1/weather-tod-r1.ask.json` (`2026-12-21T08:56:35Z`): `tod-6beats-palette=approve-6beats`, `cloud-cover-override=approve-clouds`, `midnight-readability=night-floor-100`, `local-lights-spike=approve-lights`, `hearth-windows=approve-windows`, `round1-landing-and-round2=land-r1-start-r2`. Merged `origin/main` (`c8d25cc`) cleanly (`bd1b856`, 67/67 static tests passing) and harvested `D-QWB453AEFXYCXAID` + `B-OX2MOXNFG4DNOILB`.

## Harvest
- [x] decision: Round 1 Time of Day, cloud cover, hearth windows, and bounded local point lights (`D-QWB453AEFXYCXAID`).
- [x] backlog: Round 2 Weather & Seasons (Spring, Summer, Autumn, Winter; Clear, Mist, Light/Heavy Rain, Light/Heavy Snow + distant storm lightning) building on Round 1's 5-stage `FrameAtmosphere` boundary (`B-OX2MOXNFG4DNOILB`).
