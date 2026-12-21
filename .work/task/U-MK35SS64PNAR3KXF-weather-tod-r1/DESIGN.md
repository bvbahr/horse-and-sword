# Design — Round 1: Time of Day & Night Warmth (Immobile + Carried Lights)

*Revised after `openai-codex/gpt-6.3-astra` (`medium`) design review (`horse-and-sword.review-design`): all Blocking (B1–B5), Important (I1–I10), and Minor (M1–M4) findings resolved below.*

## Problem

`gritty_lowfi` (`D-ZH3RZGOSY5JDPI3L`) currently bakes one static lighting state into each style file (`content/render/styles/*.json`) and uploads its lighting, sky, fog, and post-grade uniforms once in `Renderer.open`. Every battle and settlement renders in the same static overcast daylight, `SKY_FRAG` always draws an 80%-opaque storm cloud deck in gritty mode, architectural windows (`Surface.Window`) do not respond to dusk or nightfall, and glowing emitters (`campfire_hearth`, torches, braziers, lanterns) cast no local light onto nearby ground, armor, or faces.

Per `D-V7NZ7OSX5GAO4YUZ`, atmospheric conditions must be **orthogonal** to visual styles while keeping clear dry midday (horizon fog `240–1300 m`, wetness `0.25`, zero standing road puddles) as the default baseline. Per `D-IXVTAKKSGLMVXCRF`, all artistic values must live in validated content files with zero silent fallbacks. Per `L-2ZNWEEULIXXER4L7` and `L-Q6YLI5KWYQJF77DR`, 5,000-agent battles must preserve `pose::Instance` (60 bytes) and `pose::Part`'s cache stride and hot plain-part loop, while keeping GPU frame times well inside the 60 fps `gpc21` budget.

Round 1 scopes **Time of Day & Night Warmth** plus a spike of **both immobile and carried local dynamic point lights**. Round 2 (Seasons & Weather/Precipitation + distant storm lightning) is explicitly deferred to a follow-up task after owner review of Round 1.

## Approach

### 1. Explicit Composition Boundary & Default Contract (B1, I8, M2)

Every frame's atmospheric state is composed in one explicit 5-stage pipeline inside `client/atmosphere.pmr`:

1. **Style craft & compatibility baseline (`style::Style`)**: owns rendering craft (`mode`, `bevel_*`, `cel_bands`, `texel_m`, `specular_strength`, `rim_strength`, `height_ao`, `mud_height_m`, `metal_roughness`, `wear_strength`, `ground_a/b/dirt`, `outline_*`, `grain`, `tonemap`) plus static baseline lighting (`sun_towards`, `sun_colour`, `sky_*`, `ambient_*`, `shadow_tint`, `fog_*`, `shadows`, `shadow_strength`, `wetness`, `exposure`, `saturation`, `contrast`, `vignette`).
2. **Sampled celestial & Time-of-Day state (`atmosphere.json`)**: active ONLY when `--tod` is non-empty or `--tod-cycle > 0`. When inactive, this stage is identity: baseline `Style` lighting values remain unchanged (`key_visibility = 1.0`, `night_warmth = 0.0`, `star_intensity = 0.0`, `lunar_visibility = 0.0`, `twilight_strength = 0.0`, `env_ground_scale = 1.0`, `cloud_cover = -1.0` preserving `style_mode == 4`'s legacy overcast deck, and `local_light_gain = atmosphere.lights.default_day_light_gain`).
   - **Parity scope**: Existing non-emitter scenarios (`render_bench`, `gfx_bench_5k`, `art_showcase`, `horse_variety`, `idle_company`) preserve exact default midday baseline behavior when `--tod` is unset. Existing `campfire_hearth` gains a bounded `"campfire"` emitter (subtle `day_scale` in default daylight, rich warm glow at dusk/night) while keeping its stone-ring and coal-bed silhouette clean (with explicit `Surface.Flame` licks added to `campfire_hearth` and new fire props).
   - **Baseline style (`style_mode == 0`)**: Intentionally preserves its existing minimal unlit flat baseline shaders (early returns in sky/ground/block/post); Time-of-Day clouds, stars, window warmth, and local point lights apply to styled modes (`1..5`), with `gritty_lowfi` (`4`) as primary target and `ink_banner` (`3`) / `painted_diorama` (`1`) verified cleanly.
3. **Weather & seasonal modifiers (`WeatherState`)**: identity `WeatherState.clear()` in Round 1, carrying explicit pass-through slots (`wetness_override: ?f32`, `fog_range_mul: f32`, `cloud_cover_add: f32`, `key_atten: f32`, `shadow_atten: f32`) so Round 2 plugs into the exact same boundary without rewriting shaders.
4. **Explicit study CLI overrides (unset vs active distinct)**:
   - Every override uses an optional/sentinel unset state (`?f32` / `none` in `AtmosphereOverrides`) so setting ONE override never silently activates unrelated ToD lighting:
     - `--cloud-cover <0.0..1.0>` alone overrides ONLY `cloud_cover` (and derives overcast key/shadow attenuation from `atmosphere.json` so sky and ground illumination agree), leaving `tod_active` untouched!
     - `--night-floor <0.5..2.0>` scales nocturnal `ambient_above`, `ambient_below`, and `moon_colour` proportional to `night_warmth` (a no-op in daylight when `night_warmth == 0.0`).
     - `--lights-scale <0.0..4.0>` defaults to `1.0` when unset; `0.0` disables dynamic point lights cleanly.
5. **Derived shader uniforms (`FrameAtmosphere`)**: effective `wetness`, `fog_*`, `cloud_cover`, `env_ground_scale`, `env_cloud_amp`, `sheen_energy`, separated celestial/key directions & visibilities, shadow direction & strength, and final post-process grade (`exposure`, `saturation`, `contrast`, `vignette`, `grain`).
   - `preset.shadows == false` is preserved as an absolute disable (`shadow_strength = 0.0`, shadow pass skipped).

### 2. Celestial Arcs, Direction-Independent Twilight Handoff & Shadows (B2, I1, I2)

- **Separated Directions & Visibilities**:
  - `SKY_FRAG` always receives true `solar_dir`, `lunar_dir`, `solar_visibility`, `lunar_visibility`, `twilight_colour`, `twilight_strength`, `cloud_cover`, `star_intensity`, and content-driven sky parameters. Solar halo and horizon twilight always follow `solar_dir`, never the active shadow key.
  - `GROUND_FRAG` and `BLOCK_FRAG` receive `key_dir`, `key_colour`, `key_visibility` (`0.0..1.0`), and `shadow_strength` (`0.0..1.0`).
- **Continuous Twilight Handoff (Zero Snap Guarantee)**:
  - Solar elevation crosses the horizon cleanly via `solar.handoff_low_deg .. solar.handoff_high_deg` (e.g., `-3.5° .. +2.5°`), with a true zero-visibility deadzone (`[-1.5°, -0.5°]`) where `key_visibility == 0.0`, `key_colour == vec3(0.0)`, and `shadow_strength == 0.0`.
  - `key_dir` switches between `solar_dir` and `lunar_dir` ONLY at the midpoint of that zero-visibility deadzone (`-1.0°`).
  - Every direction-dependent shading term in `GROUND_FRAG` and `BLOCK_FRAG` fades cleanly to a direction-independent ambient result when `key_visibility == 0.0`:
    - Gritty `cloth_sheen`: `sun_graze = mix(0.775, 0.55 + 0.45 * clamp(dot(V, -key_dir) * 0.5 + 0.5, 0.0, 1.0), key_visibility)` AND modulated by `sheen_energy` (`1.0` in baseline; scales smoothly with ambient+key luminance so dark wool never glows unlit at midnight).
    - Cel shading (`cel_bands > 0.5`) and Woodcut ground (`style_mode == 3`): `lit_raw = ndotl * sh * key_visibility`, and shadow-band/ambient shading blends smoothly toward `albedo * hemi` as `key_visibility -> 0.0`.
    - `sample_gritty_env`: directional lobe multiplies by `key_colour` (`vec3(0.0)` at handoff); downward `ground_dirt` bounce multiplies by `env_ground_scale` (scaled by ambient+key luminance without double-scaling `ambient_below`); cloud reflection variation amplitude scales by `env_cloud_amp` (follows `cloud_cover`).
    - All half-vector calculations use `safe_half(L, V)` guarding `dot(L + V, L + V) <= 1e-6`.
- **Shadow Direction, Frustum Coverage & Stability (I1)**:
  - Shadow direction is constructed as a unit vector from the key's azimuth and `max(key_elev, solar.shadow_min_elev_rad)` (`cos(e) * horiz + sin(e) * AXIS_Y`).
  - `shadow_strength` fades smoothly to `0.0` as true elevation drops through `solar.shadow_fade_low_deg .. solar.shadow_fade_high_deg` (e.g., `4.0° .. 14.0°`) so shadows dissolve cleanly before shading and shadow angles diverge noticeably.
  - `light_matrix` uses a widened ortho radius (`clamp(dist * 1.25, 22.0, 125.0)`), deep caster coverage (`eye_back = radius * 3.5`, `far = radius * 6.5`) so tall structures uphill/up-sun stay inside the shadow frustum, a stable `up` basis, and shadow-texel snapping in light-view XY space to eliminate pan shimmer.
  - `sample_shadow` fades smoothly near the far depth plane (`smoothstep(0.995, 0.96, proj.z)`) in addition to XY borders.
- **Nocturnal Post-Grade Audit (I2)**:
  - Midnight keyframes use tuned `contrast_mul` (`~0.90`, keeping effective contrast near `1.01` so shadow-toe values above ~0.01 are not crushed before grain) and `grain_mul` (`~0.55`) so dark cloth, opposing tabards, steel undersides, and faces stay legible without heavy dark-zone grain noise.

### 3. Explicit Surface Vocabulary, Window Warmth & Flame Geometry (B5, I3, I5)

No fragile albedo-threshold or block-dimension heuristics. Extend `bodies::Surface` (packed in the existing 8-bit surface byte of the unchanged 60-byte `pose::Instance`):

- `Surface.Window = 24` (`"window"`): leaded glass casement (`window_glass` colour). Cool sky-reflective glass in daylight; at dusk/night, responds to `night_warmth` using a **LOD-, translation-, rotation-, and motion-invariant pane seed** (`flat out float v_pane_seed` unpacked in `BLOCK_VERT` from `meta` byte 2, tagged on the CPU via sparse `Carried.windows` matching every Tier 1/2 window to its nearest Tier 0 window anchor without touching `Part` or 60-byte `Instance`). Activation fraction, stagger span, turn-on width, warm colour, boost, and flicker rate/amplitude all come from `atmosphere.json`'s `windows` section; timber frame and full opaque diamond lead cames always mask emission.
- `Surface.Ember = 25` (`"ember"`): smouldering coal bed (campfire/brazier coals); unchanged ash-and-crack look.
- `Surface.Flame = 26` (`"flame"`): explicit authored live flame tongue!
  - Excluded from `SHADOW_VERT` (`gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return;`) so fire never casts solid cube shadows.
  - Deformed in `BLOCK_VERT` with base pinned (`tip = clamp(corner.y + 0.5, 0.0, 1.0)`), applying a tip-weighted world-up correction (`(vec3(0.0, block_size.y, 0.0) - col1) * (tip * 0.85)`) so tilted or rearing torches rise upward from their socket, plus separated intrinsic flame flutter (`atmo_time_s`) and wind-driven lean (`0.0` when wind is disabled), consistent across duplicate cube vertices.
  - Shaded in `BLOCK_FRAG` using `clamp(local_pos.y + 0.5, 0.0, 1.0)` consistently on all faces (including top faces) across content-driven `core_colour -> mid_colour -> tip_colour` and `emissive_gain`.
- `Surface.Lantern = 27` (`"lantern"`): explicit glass lantern housing (`lantern_post`); always glows warmly as a lamp (boosted with `night_warmth`), never participates in random household window occupancy.
- `Surface.Opening = 28` (`"opening"`): explicit dark architectural recess (tent entries, doorways, gate arches, arrow slits); never misclassified by palette changes, never emits light. Existing `"colour": "opening", "surface": "window"` blocks in `bodies.json` migrate cleanly to `"surface": "opening"`.
- `Surface.WindowHearth = 29` (`"window_hearth"`): explicit always-lit hearth casement (`window_warm` colour on cottages/longhouses); preserves subtle baseline warmth in daylight and brightens with gentle hearth flicker as `night_warmth` rises.

### 4. Unified Immobile & Carried Dynamic Local Point Lights (B3, B4, B5, I4, I6, I7)

#### Content & Body Schema
- `content/render/atmosphere.json` defines `lights`:
  - `max_active` (`1 .. MAX_POINT_LIGHTS = 24`), `cull_distance_m`, `fade_start_m` (`< cull_distance_m`), `hysteresis_boost` (`>= 1.0`), `default_day_light_gain`, `core_soften_m2`, `diffuse_wrap`, `ground_grazing_floor`, `specular_scale`, `max_total_radiance`, and `profiles[]` (`id`, `colour`, `intensity`, `radius_m`, `day_scale`, `offset_y_m`, `flicker_amp`, `flicker_hz`, `jitter_m`, `warm_shift`). All colours/intensities are in the renderer's linear scene-referred colour space.
- `client/bodies.pmr` adds optional `"light": "<profile_id>"` on `Block` (non-empty string if present).
- `atmosphere::bind_bodies(&atmo, shapes)` validates:
  1. Every non-empty `block.light` names a profile defined in `atmosphere.json` (even if `--lights-scale 0`!).
  2. Every body with any light-emitting block declares the **exact same sequence of light profile IDs** across all LOD forms (`forms[0..tiers]`), guaranteeing a LOD-invariant authored `slot` index!
- **Immobile props (`content/render/bodies.json`)**:
  - `campfire_hearth` (existing): `"light": "campfire"` on its `ember` block across all 3 tiers + 1 centred upright `Surface.Flame` tongue (no self-intersecting cross planes).
  - `iron_brazier` (new body + kind): iron tripod/basket + charred wood + `ember` bed (`"light": "brazier"`) + upright `Surface.Flame` lick across all 3 tiers.
  - `lantern_post` (new body + kind): timber gallows post + iron arm + hanging `Surface.Lantern` glass box (`"light": "lantern_post"`) across all 3 tiers.
- **Carried emitters (`content/render/bodies.json`)**:
  - `torchbearer` (new body + kind): foot watchman/soldier with warrior face, kettle helm, tunic/tabard, belt, shield/off-hand, wooden torch shaft + charred head + `Surface.Flame` tip (`idle: "weapon"`, `"light": "carried_torch"` across all 3 tiers; reuses `regular_spear` idle profile, zero edits to combat poses/rigs).
  - `rider_torchbearer` + `horse_torchbearer` (new body + kind): seated rider with carried torch (`idle: "weapon"`, `"light": "carried_torch"` across all 3 tiers) mounted on existing `horse`.

#### Zero-Bloat CPU Collection (`pose.pmr`, B4)
- `pose::Instance` stays **exact 60 bytes** (`assert(#sizeof(pose::Instance) == 60)`).
- `pose::Part` stays **100% unchanged** in layout and stride.
- `pose::Carried` adds only a sparse `emitters: Array[EmitterBinding]` (`part_index`, `profile`, `slot`).
- `pose::pose(...)` takes an optional reusable candidate array `emitters: ?*mut Array[atmosphere::RawEmitter]` owned by `Stage.show` (cleared via `len = 0` each frame; grows once if needed, **never truncating candidates before scoring**).
- Both existing `for part in body.parts` loops are untouched. Only AFTER placing a body's blocks, `if let out_emitters = emitters and (body.emitters.len() > 0)` invokes ONE outlined helper `collect_body_emitters(...)` reading final world translations directly from `out[body_start + b.part_index].rows[3, 7, 11]` and computing stable 64-bit identity `mix(agent_hash, (u64(mount_idx) << 8) | u64(b.slot))`.
- Note (M2): `given.unseen` (first-person avatar) skips posing in Round 1 and therefore does not emit a first-person torch light; documented as a known limitation.

#### Deterministic Bounded Selection, Hysteresis & Flicker (`atmosphere.pmr`, B3, I6)
- `atmosphere::LightSelector` (persistent across frames inside `Stage`, holding previous frame's `<= MAX_POINT_LIGHTS` active `emitter_id`s) selects up to `N = atmo.lights.max_active` (`<= 24`) lights into a tightly packed `PointLightUpload` struct (`count: int`, `eligible: int`, `candidates: int`, `pos: [MAX_POINT_LIGHTS * 4]f32`, `col: [MAX_POINT_LIGHTS * 4]f32`):
  1. Emitter-centre distance cull strictly against `cull_distance_m` from `eye` with smooth fade from `fade_start_m` to `cull_distance_m` (offscreen lights within `cull_distance_m` stay eligible; ranking uses distance to clamped look-ray segment `[eye, focus]`).
  2. Effective pre-flicker radiance scales by `mix(profile.day_scale, 1.0, local_light_gain) * lights_scale * fade`.
  3. Pre-flicker score = `(eff_intensity * profile.radius_m) / (1.0 + d_ref^2)` multiplied by `hysteresis_boost` if `emitter_id` was active in the previous frame.
  4. Strict total ordering on finite scores (`a_score > b_score`) with deterministic ascending `emitter_id` tie-breaker (`a_id < b_id`), making selection strictly transitive and invariant to candidate iteration order.
  5. Insertion into top-`N` stack slots (`O(M * N)`, zero per-frame allocations); then deterministic multi-harmonic CPU flicker (intensity, warm colour shift, bounded flame jitter) evaluated ONLY for the `<= N` winning lights!
  6. Precompute `inv_radius_sq = 1.0 / (radius_m * radius_m)` in `pos[i*4 + 3]` and pre-multiplied linear radiance in `col[i*4 + 0..2]`.

#### GL Upload & Fragment Shading (`render.pmr` + `shaders.pmr`, I4, I6, I7)
- Verified `vendor/gl.pmr:124` exposes `gl::uniform4fv(loc, count, ptr)` and `gl::uniform1i`.
- Cache `point_light_count`, `point_light_pos[0]`, `point_light_col[0]`, and scalar light-response uniform locations in `Renderer.open` (validated non-negative where active; shader link status already checked by `gl::program`).
- In `Renderer.draw` (for both `ground_program` and `block_program`): always upload `uniform1i(loc_count, count)` (resetting `0` cleanly after a lit frame!), and upload the two `uniform4fv(..., count, ...)` calls ONLY when `count > 0` (3 GL calls when active, 1 `uniform1i` when 0).
- In `GROUND_FRAG` and `BLOCK_FRAG`:
  - `if (point_light_count > 0)` uniform fast-exit branch.
  - Material invariants (`F0`, `kD_pl = (1.0 - metalness) * col`, `spec_exp`, `spec_weight`) hoisted outside the loop.
  - Coincident-emitter guard (`d2 < 1e-6`), `safe_half(L, V)`, Lagarde windowed attenuation (`dist_ratio2 = d2 * inv_r2; if (dist_ratio2 >= 1.0) continue; win = 1.0 - dist_ratio2^2; atten = (win * win) / (d2 + core_soften_m2)`), conductor diffuse suppression + positive-incidence metallic specular, bounded wrap, and HDR radiance clamp (`min(accum, vec3(max_total_radiance))`) applied before distance fog.
  - Ground wet reflections evaluate ONLY inside existing `damp_mud > 0.01` and `puddle > 0.01` masks (preserving the `wetness > 0.50` puddle gate from `D-V7NZ7OSX5GAO4YUZ`).
  - Zero reversed-edge `smoothstep` calls in new or touched shader code.

### 5. Presentation Clock, CLI Flags, Study Scenarios & 5k Active-Light Benchmark (I9, M1, M3)

- **Continuous Presentation Clock (M1)**: `--tod-cycle <sec>` advances on a continuous presentation clock (`f32(drawn) * STEP_S` in fixed capture mode; unclamped `elapsed_s` in watched Play mode) so cycle hour never jumps when `cycle_s != scenario.length_s`. Looping MP4 encodes drop the duplicate terminal frame.
- **Numeric Hour Contract (I10)**: Keyframes in `atmosphere.json` strictly require `0.0 <= hour < 24.0`, strictly ascending. CLI `--tod` accepts the 6 named beats (`midnight`, `dawn`, `midday`, `afternoon`, `evening`, `dusk`) or a finite numeric hour in `[0.0, 24.0]` (with `24.0` explicitly wrapped to `0.0` midnight; negative, `> 24.0`, or non-finite values fail loudly with `UsageError`).
- **Scenarios**:
  - `tod_hamlet` (+ `tod_hamlet` camera): medieval village edge & forward camp on rolling valley terrain (cottages, longhouse, townhouse, pavilion, tents, campfire hearth, iron braziers, lantern posts, woodland trees, infantry with banners, cavalry, common folk, patrolling foot + mounted torch-bearers).
  - `tod_lights_closeup` (+ `tod_lights_closeup` camera): eye-level camp-and-cottage vignette showcasing campfire, iron brazier, lantern post, glowing cottage windows, and moving/idling foot + mounted torch-bearers passing steel-armored soldiers.
  - `gfx_bench_5k_night` (+ `gfx_bench_5k_night` camera, I9): reproducible 5,000-agent battle fixture with `>= 32` authored visible emitters (campfires, braziers, lantern posts, foot + mounted torch-bearers) exercising both 24-active worst-case fragment shading AND overflow selector hysteresis while keeping `render_bench` and `gfx_bench_5k` completely untouched!

## Alternatives Considered

1. **Baking 6 separate style JSON files (`gritty_dawn.json`, `gritty_midnight.json`, ...)** — Rejected: violates `D-V7NZ7OSX5GAO4YUZ`, duplicates 40+ material fields, cannot drive a continuous 24h cycle, and explodes combinatorially in Round 2.
2. **Deferred lighting or tiled/clustered SSBO/compute culling** — Rejected: engine targets OpenGL 3.3 Core 4x MSAA forward HDR rendering; CPU-culled bounded uniform arrays fit cleanly with zero FBO/MSAA rework.
3. **Adding `light: int` directly onto `pose::Part`** — Rejected (per design review B4): inflates `Part` stride for all ordinary blocks; sparse `Carried.emitters` preserves exact `Part` and `Instance` layouts.
4. **Inferring flames and window types from block dimensions or tinted albedo thresholds** — Rejected (per design review B5, I3, I5): fragile to palette/model tweaks; explicit `Surface.Flame`, `Surface.Lantern`, `Surface.Opening`, and `Surface.WindowHearth` codes keep content unambiguous.
5. **Per-light shadow cubemaps** — Rejected: prohibitive draw-pass cost at 5,000 agents; unshadowed bounded firelight pools are appropriate for outdoor camps, roads, and skirmishes.

## Risks & Open Questions

- **Midnight readability vs atmosphere balance**: Addressed with `--night-floor` A/B variants (`0.65` Dark Atmospheric / `1.00` Balanced Moonlit / `1.45` Tactical Bright Moon) plus high-altitude tactical midnight view on the dert review sheet.
- **Unshadowed point-light wall bleed**: Tuned bounded radii (`8.5–12.5 m`) with steep Lagarde quartic falloff and exterior placement keep wall bleed minimal for outdoor scenes; interior light containment belongs to the future "Interiors & local lighting" notebook lane.
- **Shader occupancy / GPU cost at 5,000 agents**: Measured directly across all 5 workloads in `PLAN.md` Step 6 (inactive regression, isolated lights off vs on, 24-active high-coverage midnight, >24-candidate overflow selector, and tiered/full CPU posing + compiled `p_pose_pose` size check). Keep an optional shader-variant fallback in reserve only if measurements show an inactive regression.
- **Active sibling work (`s-chop-thrust`)**: Do not edit `content/render/poses.json`, melee combat rules, or existing fighter weapon rigs.
