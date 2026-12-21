# Plan — Round 1: Time of Day & Night Warmth (Immobile + Carried Lights)

*Revised after `openai-codex/gpt-6.3-astra` (`medium`) design review (`horse-and-sword.review-design`).*

## Steps

- [x] **Step 1: Plan & design review (`6.3-astra medium` via `agent-herder`)**
  - Completed read-only review on `openai-codex/gpt-6.3-astra` (`medium`). Incorporated all Blocking (B1–B5), Important (I1–I10), and Minor (M1–M4) revisions into `DESIGN.md` and `PLAN.md`.

- [x] **Step 2: Explicit surfaces, body light bindings, atmosphere content & loader (`bodies.pmr`, `atmosphere.pmr`, `atmosphere.json`)**
  - Extend `client/bodies.pmr`:
    - Add explicit `Surface.Flame` (26), `Surface.Lantern` (27), `Surface.Opening` (28), `Surface.WindowHearth` (29).
    - Add optional `"light"` field on `Block` (non-empty string if present).
  - Create `content/render/atmosphere.json` holding ALL artistic & lighting values (solar/lunar arcs, shadow elevation/fade/handoff thresholds, sky cloud/twilight/moon/star params, window occupancy/stagger/colour/flicker params, flame colours/flicker/wind-lean, point-light attenuation/wrap/specular/HDR-clamp/hysteresis + 4 light profiles, 6 named beats + transition anchor keyframes).
  - Update `content/render/bodies.json`:
    - Migrate `"colour": "opening", "surface": "window"` blocks to `"surface": "opening"`, and `"colour": "window_warm", "surface": "window"` blocks to `"surface": "window_hearth"`.
    - Tag `campfire_hearth` with `"light": "campfire"` across all 3 tiers + 1 centred upright `Surface.Flame` tongue.
    - Add immobile bodies/kinds `iron_brazier` and `lantern_post` (all 3 tiers, consistent emitter slots).
    - Add carried bodies/kinds `torchbearer` and `rider_torchbearer` + `horse_torchbearer` (all 3 tiers, `idle: "weapon"`, consistent emitter slots; existing combat rigs untouched).
  - Create `client/atmosphere.pmr` implementing:
    - Strict `Atmosphere.load` + `bind_bodies` (validating every `block.light` profile reference and cross-tier emitter slot consistency, even when lights are scaled to 0).
    - 5-stage `compose_frame` pipeline (`Style` baseline -> cyclic ToD Hermite interpolation -> `WeatherState.clear()` hook -> explicit unset-aware CLI overrides -> derived `FrameAtmosphere` with separated `solar_dir`/`lunar_dir`/`key_dir`/`shadow_dir`, zero-visibility twilight handoff deadzone, `env_ground_scale`, `env_cloud_amp`, `sheen_energy`, effective `wetness`, post grade).
    - `LightSelector` with stable 64-bit `emitter_id`, distance fade, look-segment scoring, deterministic tie-breaking, temporal hysteresis, top-`N` selection (`N = max_active <= MAX_POINT_LIGHTS`), CPU multi-harmonic flicker, and tightly packed `PointLightUpload` buffers.
  - Create `client/atmosphere_test.pmr` covering positive + negative tests (I10):
    - Schema rejection (unknown/empty/duplicate IDs, missing/duplicate required beats, out-of-range/unsorted keyframes, invalid numeric hours including negative/`>24`/NaN/Inf, invalid radii/fade/fog/shadow thresholds, unknown nested fields, inconsistent cross-tier emitter slots, unknown `block.light` profile).
    - Cyclic wraparound (`23.99 -> 0.01`) and `24.0` CLI alias for midnight.
    - Twilight handoff continuity across both sunrise and sunset (`dt = 0.01 h`): true zero-visibility/zero-radiance/zero-shadow interval on both sides of the `key_dir` flip.
    - Default `from_style` parity and unset-override isolation (`--cloud-cover` alone does not replace baseline ToD).
    - Overflow selector invariants: equal-score crowds, candidate iteration-order invariance, temporal hysteresis stability, `max_active < 24`, and executable CPU/GLSL capacity & packing checks.

- [x] **Step 3: Zero-bloat sparse emitter collection in `pose.pmr` & pose tests**
  - Update `client/pose.pmr` keeping `Instance` (exact 60 bytes) and `Part` (unchanged layout/stride) untouched:
    - Add sparse `emitters: Array[EmitterBinding]` on `Carried`.
    - Resolve bindings once in `Rig.build` (updating callers in `main.pmr`, `pose_test.pmr`, `avatars_test.pmr`, `scenario_test.pmr`).
    - Pass reusable `emitters: ?*mut Array[atmosphere::RawEmitter]` (owned outside `pose()`'s stack in `Stage.show`; never truncates raw candidates) and invoke one outlined `collect_body_emitters` helper AFTER either existing hot placement loop when `body.emitters.len() > 0`.
  - Add tests in `client/pose_test.pmr` verifying immobile & carried torches (`torchbearer`, `horse_torchbearer`) emit world-space light positions matching gait bob, idle sway, saddle bounce, and terrain elevation, and maintain stable `emitter_id` across Tier 0 / Tier 1 / Tier 2 LOD crossings.

- [x] **Step 4: Shaders, dynamic uniform uploads, presentation clock & CLI flags (`shaders.pmr`, `render.pmr`, `stage.pmr`, `main.pmr`)**
  - Update `client/shaders.pmr`:
    - `SHADOW_VERT`: exclude `Surface.Flame` (26) cleanly from directional shadows.
    - `SKY_FRAG`: separated `solar_dir`/`lunar_dir`/`solar_visibility`/`lunar_visibility`, variable `cloud_cover` (`< 0` legacy parity), content-driven twilight horizon band, moon disc + mare mottling + lunar halo, cloud-occluded twinkling starfield.
    - `GROUND_FRAG`: dynamic key uniforms, direction-independent woodcut handoff (`key_visibility`), far-depth shadow edge fade, bounded `MAX_POINT_LIGHTS` (24) Lagarde windowed diffuse loop + wet reflections strictly gated on existing `damp_mud`/`puddle` masks, zero reversed-edge `smoothstep`.
    - `BLOCK_VERT`: base-pinned world-up + wind-leaning flame flicker for `Surface.Flame` (26), plus LOD-invariant `flat out float v_pane_seed`.
    - `BLOCK_FRAG`: `safe_half(L, V)`, direction-independent twilight handoff in gritty `cloth_sheen` and `cel_bands`, `env_ground_scale` + `env_cloud_amp` in `sample_gritty_env`, explicit `Surface.Opening` (28) / `Surface.Window` (24) / `Surface.WindowHearth` (29) / `Surface.Lantern` (27) / `Surface.Flame` (26), and bounded `MAX_POINT_LIGHTS` (24) PBR diffuse + metallic specular loop (conductor diffuse suppressed, specular gated on positive incidence, hoisted invariants, HDR radiance clamp).
    - `POST_FRAG`: dynamic per-frame `exposure`, `saturation`, `contrast`, `vignette`, `grain` uploads.
  - Update `client/render.pmr`:
    - Cache all dynamic sky, ground, block, post, and light uniform locations in `Renderer.open` (verified via active checks; zero `glGetUniformLocation` per frame).
    - Implement texel-stabilized widened `light_matrix` with deep caster range and stable `up` basis; preserve `preset.shadows == false` as absolute disable.
    - Upload `FrameAtmosphere` per frame (skipping redundant static updates where clean) and point lights via `uniform1i` (always resetting `0` cleanly) + `2x uniform4fv` only when `count > 0`.
  - Update `client/stage.pmr` & `client/main.pmr`:
    - Continuous presentation clock for `--tod-cycle` (M1), reusable `Array[atmosphere::RawEmitter]` & `LightSelector` in `Stage.show`, bench logging of active selected light counts (`I9`), and validated CLI flags (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`).

- [x] **Step 5: Study scenarios, 5k active-light bench fixture, checks & `6.3-astra medium` implementation review**
  - Add locked-camera study scenarios (`tod_hamlet`, `tod_lights_closeup`) and reproducible 5,000-agent active-light benchmark fixture (`gfx_bench_5k_night` with `>= 32` visible emitters) plus cameras; verify all in `client/scenario_test.pmr`.
  - Run `mise run check`, `mise run build:client-release`, and verify compiled `p_pose_pose` code/stack size against `main`.
  - Export full `git diff main...HEAD` and run `6.3-astra medium` via `agent-herder` for the **Implementation Review**; fix every valid finding and re-verify `mise run check`.

- [x] **Step 6: Visual captures, visual inspection, 5-workload `gpc21` benchmarks & dert review sheet**
  - Capture & visually inspect via `read_file`:
    - Locked-camera 6-beat Time-of-Day stills on `tod_hamlet` (Dawn, Midday, Afternoon, Evening, Dusk, Midnight) + 2x3 contact grid.
    - Cloud-cover strip (`0.05` Clear / `0.45` Broken / `0.90` Overcast).
    - Midnight readability A/B (`--night-floor` `0.65` / `1.00` / `1.45`) + high-altitude tactical midnight formation view.
    - Immobile + carried lights close-up (`tod_lights_closeup`: lights off vs on, plus 30 fps looping clip with flickering campfire/brazier/lantern, glowing windows, patrolling foot + mounted torch-bearers).
    - Smooth 24h cycle 30 fps clip on `tod_hamlet` (dropping duplicate terminal frame) + sunrise/sunset twilight-handoff diagnostic frame pairs.
    - Diagnostic sanity shots (M3): dry vs wet (`gritty_dark_iron` + `--tod midnight`) ground under identical local lights, `ink_banner` non-gritty style sanity check, shadows-disabled check, LOD crossing check, and camera pan across >24 lights.
  - Run 3-repeat interleaved headless `gpc21` benchmarks covering all 5 workloads (I9):
    1. `main` vs branch unchanged midday zero emitters (`render_bench` tiered+full, `gfx_bench_5k`).
    2. `gfx_bench_5k_night` `--lights-scale 0` vs `--lights-scale 1` (isolated local-light cost).
    3. `gfx_bench_5k_night --tod midnight` (24 active lights, high screen coverage).
    4. `gfx_bench_5k_night --tod midnight` with `>= 32` candidates (overflow selector cost & recorded selected count).
    5. Compiled `p_pose_pose` size/stack check + CPU pose timings.
  - Update Visual Notebook (`Studying`), publish `/opt/coding/share/horse-and-sword/weather-tod-r1/weather-tod-r1.ask.json`, run `dert check`, run independent review audit, push shelf & feature branch, close all `agent-herder` tasks/watcher, and delete scratch frames.

## Verification

1. **Content & Orthogonality**: `client/atmosphere_test.pmr` passes all positive and negative validation tests (unknown/empty/duplicate IDs, bad hours/ranges, inconsistent cross-tier emitter slots, `from_style` parity, unset override isolation, twilight handoff deadzone continuity, deterministic overflow selection & hysteresis).
2. **Hot-Path & Rendering Invariants**: `assert(#sizeof(pose::Instance) == 60)`, unchanged `pose::Part` stride, executable CPU/GLSL light packing checks, `pose_test.pmr` verifying carried torch motion + LOD-invariant `emitter_id`, and compiled `p_pose_pose` stack/code-size check against `main`.
3. **Mandatory Reviewer Gate**: Both Plan+Design review (done) and Implementation review completed via `agent-herder` on `openai-codex/gpt-6.3-astra` (`medium` effort), verified via `agent-herder status`, findings logged in `STATE.md`.
4. **Performance & Static Checks**: `mise run check` and `reuse lint` green; 3-repeat interleaved `gpc21` 5-workload benchmarks show no inactive regression and strong 60 fps headroom even at 5,000 agents with 24 active lights.
5. **Visual & Review Sheet**: Every rendered PNG/MP4 inspected with `read_file`; `dert check` passes on `weather-tod-r1.ask.json`; independent review audit clean.
