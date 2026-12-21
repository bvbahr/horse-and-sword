# Plan — Round 1: Time of Day & Night Warmth (Immobile + Carried Lights)

## Steps

- [ ] **Step 1: Plan & design review (`6.3-astra medium` via `agent-herder`)**
  - Launch read-only `pi` reviewer on `openai-codex/gpt-6.3-astra` (`medium` thinking) over `DESIGN.md`, `PLAN.md`, and relevant client files (`style.pmr`, `render.pmr`, `pose.pmr`, `shaders.pmr`, `bodies.pmr`).
  - Address every valid design/architecture finding in `DESIGN.md` and `PLAN.md`, commit records, and transition task to `execute`.

- [ ] **Step 2: Atmosphere content schema, loader, 24h interpolation & point-light selection**
  - Create `content/render/atmosphere.json` with solar/lunar arc parameters, 6 named Time-of-Day beats (`midnight`, `dawn`, `midday`, `afternoon`, `evening`, `dusk`) + transition anchors, and 4 local point-light profiles (`campfire`, `brazier`, `lantern_post`, `carried_torch`).
  - Create `client/atmosphere.pmr` implementing strict `Atmosphere.load` (validating all `bodies.json` `"light"` references), `resolve_tod` (named beat or numeric hour), `FrameAtmosphere.from_style` / `sample` (cyclic Hermite interpolation, twilight shadow handoff, night-floor scaling, `env_ground_scale`), and CPU `LightBatch` selection + smooth pop-free culling + deterministic multi-harmonic flicker.
  - Create `client/atmosphere_test.pmr` testing schema validation, unknown light profile rejection, cyclic 24h wraparound continuity (23.99 -> 0.01), twilight shadow handoff continuity, `from_style` exact baseline parity, and top-24 light selection + pop-free attenuation.

- [ ] **Step 3: Body emitter tags, new light props/carriers, and zero-overhead CPU light collection**
  - Extend `client/bodies.pmr` `Block` with optional `"light"` field (non-empty string if present).
  - Update `content/render/bodies.json` with `"light": "campfire"` (+ upright flame licks) on `campfire_hearth`, plus new immobile bodies/kinds (`iron_brazier`, `lantern_post`) and carried-light bodies/kinds (`torchbearer`, `rider_torchbearer` + `horse_torchbearer`) across all 3 LOD tiers. Keep existing combat rigs untouched.
  - Update `client/pose.pmr` (`Rig.build` resolving light profile indices + `has_lights` flag, outlined `collect_light` helper leaving the plain-part hot loop untouched and `pose::Instance` at exact 60 bytes) and add unit tests in `client/pose_test.pmr` verifying immobile & carried torch world positions track gait, idle sway, and terrain height.

- [ ] **Step 4: Dynamic atmosphere, sky/stars/moon/clouds, window warmth & point-light shaders**
  - Update `client/shaders.pmr`:
    - `SKY_FRAG`: variable `cloud_cover` (`< 0` legacy parity), sun disc + horizon twilight glow band, moon disc with subtle mare detail + lunar halo, subtle cloud-occluded twinkling starfield.
    - `GROUND_FRAG`: dynamic atmosphere uniforms + bounded `MAX_POINT_LIGHTS` (24) Lagarde windowed inverse-square diffuse + wet-mud/puddle reflection loop with `point_light_count > 0` fast exit.
    - `BLOCK_VERT`: subtle flame-tip flicker on small upright `Surface.Ember` blocks.
    - `BLOCK_FRAG`: `env_ground_scale` in `sample_gritty_env`, automatic dusk/night `night_warmth` hearth glow on `Surface.Window` (staggered per-pane turn-on across `window_glass` + boosted flickering `window_warm`), animated upright flame branch in `Surface.Ember`, and bounded `MAX_POINT_LIGHTS` (24) PBR diffuse + metallic specular loop with `point_light_count > 0` fast exit.
  - Update `client/render.pmr`, `client/stage.pmr`, and `client/main.pmr`:
    - Cache dynamic sky/ground/block/post uniform locations in `Renderer.open` (zero `glGetUniformLocation` per frame).
    - Upload `FrameAtmosphere` and packed `point_light_pos[24]` / `point_light_col[24]` per frame in `Renderer.draw` with shadow-caster low-elevation clamping (`y >= 0.18`).
    - Wire CLI flags (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`) and strict range validation.

- [ ] **Step 5: Study scenarios, static checks & implementation review (`6.3-astra medium` via `agent-herder`)**
  - Add locked-camera study scenarios `tod_hamlet` and `tod_lights_closeup` (plus cameras) and verify all new kinds/scenarios in `client/scenario_test.pmr`.
  - Run `mise run check` and `mise run build:client-release`.
  - Export full diff (`git diff main...HEAD`) and run `6.3-astra medium` via `agent-herder` for implementation review; address every valid finding and re-verify `mise run check`.

- [ ] **Step 6: Visual rendering, visual inspection, 5k `gpc21` benchmarks & dert review sheet**
  - Capture locked-camera 1920x1080 renders on `tod_hamlet` across all 6 beats (Dawn, Midday, Afternoon, Evening, Dusk, Midnight), cloud-cover strip (Clear 0.05 / Broken 0.45 / Overcast 0.90), Midnight readability A/B (`--night-floor` 0.65 / 1.00 / 1.45), and Lights Off vs On at Midnight.
  - Capture 30 fps looping MP4 clips: smooth 24h cycle timelapse on `tod_hamlet`, and midnight immobile+carried lights vignette on `tod_lights_closeup` (flickering campfire/brazier/lantern, glowing windows, patrolling foot + mounted torch-bearers).
  - Visually inspect every still and clip via `read_file`, iterate tuning if anything looks off (e.g., blown-out highlights, flat night, jittery flames, awkward shadows).
  - Run 3-repeat interleaved headless `gpc21` benchmarks (`render_bench` tiered+full, `gfx_bench_5k` midday baseline vs Round 1 midday vs Round 1 midnight with 24 active lights).
  - Update Visual Notebook (`Studying`), publish `/opt/coding/share/horse-and-sword/weather-tod-r1/weather-tod-r1.ask.json`, validate with `dert check`, run independent review audit, push shelf & branch, and clean up scratch frames and `agent-herder` panes/watcher.

## Verification

1. **Content & Orthogonality**: `client/atmosphere_test.pmr` verifies strict schema/bounds checking, unknown `"light"` rejection, cyclic 24h wraparound, and `FrameAtmosphere.from_style` parity with `gritty_lowfi.json`.
2. **Sky, Window Warmth & Lights**: Visually verified across all 6 rendered stills + 24h cycle clip + close-up lights clip via `read_file`; `client/pose_test.pmr` verifies carried torch emitters track gait, idle motion, and terrain elevation.
3. **Mandatory Reviewer Gate**: Both Plan+Design review and Implementation review completed via `agent-herder` on `openai-codex/gpt-6.3-astra` (`medium` thinking), verified via `agent-herder status` (`came up on`), with findings logged in `STATE.md`.
4. **Quality & Performance**: `mise run check` green (zero warnings/failures), `reuse lint` clean, and 3-repeat interleaved `gpc21` benchmarks confirm `render_bench` and `gfx_bench_5k` (both 0-light midday and 24-light midnight) stay far inside 60 fps.
5. **Review Sheet**: `dert check` passes on `weather-tod-r1.ask.json`, independent review audit clean, exact `dert url` links delivered to owner.
