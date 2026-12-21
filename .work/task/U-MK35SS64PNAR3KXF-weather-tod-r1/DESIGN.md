# Design — Round 1: Time of Day & Night Warmth (Immobile + Carried Lights)

## Problem

`gritty_lowfi` (`D-ZH3RZGOSY5JDPI3L`) currently bakes one static lighting state into each style file (`content/render/styles/*.json`) and uploads its lighting, sky, fog, and post-grade uniforms once in `Renderer.open`. Every battle and settlement renders in the same static overcast daylight, `SKY_FRAG` always draws an 80%-opaque storm cloud deck in gritty mode, architectural windows (`Surface.Window`) do not respond to dusk or nightfall, and glowing emitters (`campfire_hearth`, torches, braziers, lanterns) cast no local light onto nearby ground, armor, or faces.

Per `D-V7NZ7OSX5GAO4YUZ`, atmospheric conditions must be **orthogonal** to visual styles while keeping clear dry midday as the default baseline. Per `D-IXVTAKKSGLMVXCRF`, all tuning values must live in content files and fail loudly on invalid references (zero silent fallbacks). Per `L-2ZNWEEULIXXER4L7` and `L-Q6YLI5KWYQJF77DR`, 5,000-agent battles must stay comfortably inside the 60 fps `gpc21` frame budget without bloating `pose::Instance` (60 bytes) or `p_pose_pose`'s hot plain-part loop.

Round 1 scopes **Time of Day & Night Warmth** plus a spike of **both immobile and carried local dynamic point lights**. Round 2 (Seasons & Weather/Precipitation + distant storm lightning) is explicitly deferred to a follow-up task after owner review of Round 1.

## Approach

### 1. Content-Driven Orthogonal Atmosphere (`content/render/atmosphere.json` + `client/atmosphere.pmr`)

All Time-of-Day parameters live in a single strictly validated content document `content/render/atmosphere.json`, loaded by `client/atmosphere.pmr`:

- **Celestial Arcs (`solar` and `lunar` sections)**:
  - Parameterized sunrise/sunset solar path (azimuth start/sweep, peak elevation, north-hemisphere tilt, twilight handoff thresholds) and opposing lunar path (azimuth offset, peak elevation, moon angular radius).
  - Sun direction and moon direction are computed analytically from cyclic `hour` in `[0.0, 24.0)`.
  - **Single Shadow-Map Directional Key & Twilight Handoff**: The renderer keeps a single 2048x2048 directional shadow pass. During daylight, the directional key light tracks the sun; at night, it tracks the moon so terrain, buildings, and soldiers retain crisp 3D silhouettes, steel glints, and grounded shadows rather than flat ambient soup. Across the narrow twilight handoff band (sun dipping below horizon), directional key radiance and `shadow_strength` smoothly fade through `0.0`, preventing any abrupt shadow-direction jump during a continuous 24h cycle. For low sun angles, `light_matrix` clamps shadow-caster elevation `y >= 0.18` (while shading continues down to horizon) to avoid frustum stretching and shadow acne.
- **Cyclic 24h Keyframes & 6 Named Beats**:
  - Named presets (`dawn` 06:00, `midday` 12:30, `afternoon` 15:30, `evening` 18:30, `dusk` 20:15, `midnight` 00:00) plus transition anchor keyframes (`pre_dawn` 04:45, `late_morning` 09:30, `nightfall` 21:45) sorted strictly ascending in `[0.0, 24.0)`.
  - Each keyframe holds: `sky_zenith`, `sky_horizon`, `sun_halo`, `twilight_colour`, `twilight_strength`, `cloud_colour`, `hill_colour`, `sun_colour`, `moon_colour`, `ambient_above`, `ambient_below`, `shadow_tint`, `fog_colour`, `fog_start_m`, `fog_end_m`, `fog_density`, `shadow_strength`, `cloud_cover`, `star_intensity`, `night_warmth`, `local_light_gain`, `exposure_mul`, `saturation_mul`, `contrast_mul`, `vignette_add`.
  - `atmosphere::sample` performs cyclic smooth-Hermite (`smoothstep`) interpolation on `hour mod 24.0` and composes orthogonally onto the active `style::Style`:
    - `Style` retains rendering craft (`mode`, `bevel_*`, `cel_bands`, `texel_m`, `specular_strength`, `rim_strength`, `height_ao`, `mud_height_m`, `metal_roughness`, `wear_strength`, `ground_a/b/dirt`, `outline_*`, `grain`, `tonemap`, base `wetness`, base `exposure/saturation/contrast/vignette`).
    - When no ToD override is active (`--tod ""` and `--tod-cycle 0` and `--cloud-cover < 0` and `--night-floor < 0`), `FrameAtmosphere.from_style(preset)` reproduces the exact baseline `Style` lighting bit-for-bit (`cloud_cover = -1.0` preserves legacy sky deck, `star_intensity = 0`, `night_warmth = 0`, `env_ground_scale = 1.0`).
    - When ToD is active, post-process grading multiplies (`preset.exposure * atmo.exposure_mul`, `preset.saturation * atmo.saturation_mul`, `preset.contrast * atmo.contrast_mul`) and adds (`clamp(preset.vignette + atmo.vignette_add, 0, 1)`).
    - `night_floor` override (`--night-floor <0.5..2.0>`, default `1.0`) scales nocturnal `ambient_above`, `ambient_below`, and `moon_colour` proportional to `night_warmth`, enabling locked-camera midnight readability A/B comparisons (Dark Atmospheric vs Balanced Moonlit vs Tactical Bright Moon).

### 2. Sky, Variable Cloud Cover, Twilight Band, Moon & Starfield (`SKY_FRAG`)

- **`cloud_cover` uniform**:
  - `< 0.0`: exact legacy `style_mode == 4` overcast deck (preserves existing baseline snapshots).
  - `0.0 .. 1.0`: variable northern European cloud deck — clear skies at `0.0`, broken cumulus/stratocumulus with backlit sun/twilight silver-gold rims at `0.3–0.6`, heavy overcast deck at `0.85–1.0` (ready for Round 2 precipitation).
- **Sun disc & directional twilight band**:
  - Soft solar disc attenuated by cloud opacity (`1.0 - cloud_mask * 0.85`).
  - Directional horizon twilight glow centered on the sun's azimuth (`exp(-h * 7.0) * pow(max(dot(horiz_dir, sun_horiz), 0.0), 2.5) * twilight_strength`), so dawn and dusk paint a warm copper/rose horizon band beneath a deep slate-indigo zenith.
- **Moon disc & subtle starfield**:
  - Pale silver-ivory moon disc at `moon_towards` with subtle procedural mare mottling and soft lunar halo, suppressed by clouds and daylight.
  - Procedural upper-hemisphere starfield gated on `star_intensity > 0.005`, masked by horizon fade and `(1.0 - cloud_mask)`, with gentle low-amplitude twinkling and restrained magnitude distribution (natural pinpoints, never cartoonish glitter).
- **Grounded nocturnal metallic IBL (`sample_gritty_env` in `BLOCK_FRAG`)**:
  - Currently `sample_gritty_env` adds unscaled `ground_dirt * 0.58` to downward reflections. We add a CPU-precomputed `env_ground_scale` uniform (`1.0` in baseline `from_style`; smoothly scaled by sky+key luminance when ToD is active) so downward ground bounce on burnished steel and riveted chainmail darkens physically at night instead of reflecting bright daytime mud.

### 3. Automatic Dusk/Night Hearth Window Warmth (`Surface.Window` in `BLOCK_FRAG`)

- New uniform `night_warmth` (`0.0` at midday .. `1.0` at midnight).
- Shadowy openings (`is_opening`, e.g., tent doors, gate arches, arrow slits) remain dark.
- Existing `window_warm` panes preserve baseline daylight appearance when `night_warmth == 0.0` and brighten smoothly toward dusk/night with a subtle slow hearth flicker.
- Existing `window_glass` panes (cottages, townhouses, town hall) use a deterministic per-building/per-pane hash (`hash21(vec2(seed_u, part_u * 1.37))`): ~72% of panes stagger organically into warm tallow-candle amber glow across evening and dusk while ~28% remain dark moonlit leaded glass, preserving timber mullions and diagonal lead cames in crisp silhouette. Zero point-light slots consumed.

### 4. Unified Immobile & Carried Dynamic Local Point Lights

#### Content & Body Schema
- `atmosphere.json` defines `lights`: `max_active` (up to `MAX_POINT_LIGHTS = 24`), `cull_distance_m`, `fade_start_m`, and named `profiles[]` (`id`, `colour`, `intensity`, `radius_m`, `day_scale`, `offset_y_m`, `flicker_amp`, `flicker_hz`, `jitter_m`, `warm_shift`).
- `client/bodies.pmr` adds an optional `"light": "<profile_id>"` string field on `Block` (default `""`). `atmosphere::Atmosphere.load` validates every non-empty `block.light` against `atmosphere.json` (strict failure on unknown profile; matches the `idle_profile` validation pattern).
- **Immobile light emitters (`content/render/bodies.json`)**:
  - `campfire_hearth` (existing): tag its `ember` block with `"light": "campfire"` across all 3 LOD tiers and add 2 small crossed upright ember flame licks in Tier 0/1 so fire reads in silhouette as well as from above.
  - `iron_brazier` (new body + kind): forged iron tripod/basket with charred wood and glowing `ember` bed + flame lick (`"light": "brazier"`), 3 LOD tiers.
  - `lantern_post` (new body + kind): timber gallows post with iron bracket and hanging `window_warm` glass lantern (`"light": "lantern_post"`), 3 LOD tiers.
- **Carried light emitters (`content/render/bodies.json`)**:
  - `torchbearer` (new body + kind): foot watchman/soldier with warrior face, kettle helm, tunic/tabard, leather belt, buckler/free off-hand, and pitch-wrapped wooden torch held forward-up in the weapon hand (`idle: "weapon"`), tipped with a glowing `ember` flame block tagged `"light": "carried_torch"` across all 3 LOD tiers. Reuses existing `regular_spear` idle profile (zero edits to combat poses or sibling melee rigs).
  - `rider_torchbearer` + `horse_torchbearer` (new body + kind): seated mounted scout carrying a lit torch (`idle: "weapon"`, `"light": "carried_torch"`), riding the existing `horse` body so mounted night patrols carry swaying saddle-locked firelight.
- **Ember Flame Rendering (`BLOCK_VERT` + `BLOCK_FRAG`)**:
  - Upright narrow `Surface.Ember` blocks (`block_size.y > block_size.x * 1.1 && block_size.x < 0.45`) get gentle vertex-top flame flicker in `BLOCK_VERT` and an animated bright-core-to-amber-tip fire shader branch in `BLOCK_FRAG`, while flat coal beds preserve their smouldering ash-and-crack look.

#### CPU Light Collection & Zero-Overhead 5k Hot Path (`L-Q6YLI5KWYQJF77DR`)
- `pose::Instance` stays **exact 60 bytes**.
- `pose::Part` stores `light: int` (`-1` for non-emitting blocks); `pose::Carried` caches `has_lights: bool`.
- In `pose::pose(...)`, an optional `mut lights: *mut LightCollector` (or empty/bounded collector buffer) receives raw world-space emitters ONLY when `body.has_lights` is true:
  - The branch-free plain-part hot loop for non-fighting/non-idle non-light bodies (100% of agents in `render_bench` and `gfx_bench_5k`) is **completely untouched** — just one outer `if body.has_lights` check per body, and emitter recording is outlined into `collect_light(...)` to keep `p_pose_pose`'s stack compact.
  - World position is read directly from the placed block's final transform (`inst.rows[3]`, `inst.rows[7]`, `inst.rows[11]`), so carried torches automatically inherit walking stride bob, arm swing, heading, idle breathing/weapon sway, horse saddle motion, and terrain elevation with zero duplicated transform math.
- **Per-Frame CPU Selection, Smooth Pop-Free Culling & Flicker (`client/atmosphere.pmr`)**:
  - Given collected emitters, camera `(eye, target)`, `time_s`, `local_light_gain`, and `lights_scale`:
  - Distance cull against `cull_distance_m` with smooth fade starting at `fade_start_m`.
  - Score each candidate by perceptual contribution `(intensity * radius_m) / (1.0 + d_ref^2)` where `d_ref` is distance to the clamped camera look segment `[eye, focus]` (so lights near both the foreground and framed focal area win cleanly).
  - Select the top `N <= MAX_POINT_LIGHTS` (24) into fixed stack arrays (O(M * 24), zero per-frame heap allocations). If overflowed (`M > 24`), softly ramp the weakest kept lights against the 25th light's score so panning never pops.
  - Compute deterministic multi-harmonic flicker (intensity, warm colour shift, and small open-flame spatial jitter) per active light on CPU once per frame — zero per-pixel trig on GPU!
  - Upload in 2 GL calls (`gl::uniform4fv` for `point_light_pos[24]` and `point_light_col[24]`, plus `uniform1i` for `point_light_count`) per pass (`GROUND_FRAG` and `BLOCK_FRAG`).

#### Fragment Shader Point-Light Shading (`GROUND_FRAG` & `BLOCK_FRAG`)
- `if (point_light_count > 0)` fast-exit branch: uniform across all pixels -> **0.00 ms GPU overhead** when `point_light_count == 0` (such as `render_bench` and `gfx_bench_5k`).
- Windowed inverse-square attenuation (Lagarde/Frostbite):
  - `dist_ratio2 = d2 * inv_r * inv_r`; early `continue` if `>= 1.0`.
  - `win = 1.0 - dist_ratio2 * dist_ratio2`; `atten = (win * win) / (d2 + 0.85)`.
  - Smooth finite-core denominator (`+ 0.85`) prevents blinding blowouts right on the torchbearer's hand while casting warm legible light across faces, tabards, horses, and ground.
- `BLOCK_FRAG`: warm diffuse + subtle wrap fill (`0.14`) so nearby faces read clearly + crisp Blinn-Phong metallic specular highlight weighted by `metalness` and roughness so steel helms and chainmail glint in firelight! Added before distance fog.
- `GROUND_FRAG`: diffuse ground pool with gentle low-incidence floor (`max(dot(n, L), 0.0) * 0.88 + 0.12`) + warm wet-mud/puddle reflection glint when `wetness > 0`, added before distance fog.

### 5. CLI Flags & Study Scenarios

- New CLI flags in `client/main.pmr`:
  - `--tod <name|hour>` (`dawn`, `midday`, `afternoon`, `evening`, `dusk`, `midnight`, or float `0..24`; empty uses style default).
  - `--tod-cycle <sec>` (`> 0` runs a full 24h cycle in `<sec>` seconds of playback, starting at `--tod` hour or `0.0`).
  - `--cloud-cover <0..1>` (`< 0` uses atmosphere/style default).
  - `--lights-scale <0..4>` (`< 0` uses `1.0`; `0.0` disables dynamic point lights).
  - `--night-floor <0.5..2.0>` (`< 0` uses `1.0`; scales nocturnal ambient + moonlight for readability A/B).
- Study scenarios & locked cameras:
  - `tod_hamlet` (`content/render/scenarios/tod_hamlet.json` + camera `tod_hamlet.json`): rich medieval village edge & forward camp on rolling terrain — cottages + longhouse + townhouse with windows, pavilion + camp tents, campfire hearth, iron braziers, road lantern posts, pine/oak/birch trees, infantry company with banners, cavalry troop, common folk, AND patrolling foot + mounted torch-bearers! Used for all 6 ToD stills, the 24h timelapse clip, cloud-cover comparison, and midnight readability A/B.
  - `tod_lights_closeup` (`content/render/scenarios/tod_lights_closeup.json` + camera `tod_lights_closeup.json`): tight camp-and-cottage vignette showcasing flickering campfire, iron brazier, lantern post, glowing cottage windows, and moving/idling foot + mounted torch-bearers passing steel-armored soldiers and faces at eye level.

## Alternatives Considered

1. **Baking 6 separate style JSON files (`gritty_dawn.json`, `gritty_midnight.json`, ...)**
   - *Rejected*: Violates `D-V7NZ7OSX5GAO4YUZ` (atmosphere must stay orthogonal to styles), duplicates 40+ material fields per style, cannot run a continuous 24h cycle, and breaks down when Round 2 multiplies 6 ToDs x 4 seasons x 6 weather states.
2. **Deferred lighting or tiled/clustered light culling (`GL_ARB_shader_storage_buffer_object` / compute)**
   - *Rejected*: Engine targets OpenGL 3.3 Core with 4x MSAA forward HDR rendering (`client/render.pmr`), where an MSAA forward loop over `<= 24` CPU-culled, CPU-flickered uniform `vec4` lights needs zero architectural rewrite, zero extra FBOs, zero MSAA resolve artifacts, and costs 0.00 ms when inactive and well under 1 ms GPU when all 24 lights are active on `gpc21`.
3. **Putting light emitters on `AgentView` or `Scenario` instead of `Block` in `bodies.json`**
   - *Rejected*: Attaching `"light"` directly to rigid `Block`s in `bodies.json` unifies immobile props (`campfire_hearth`, `iron_brazier`, `lantern_post`) and carried lights (`torchbearer`, `horse_torchbearer`) under one data-driven mechanism, automatically inherits walking gait, arm swing, idle sway, and saddle bounce via posed block matrices, and requires zero changes to `core/` simulation or netcode snapshots.
4. **Per-light shadow cubemaps for point lights**
   - *Rejected*: Even 4 cubemaps = 24 extra geometry passes over tens of thousands of rigid blocks, blowing the 5,000-agent 60 fps budget. Bounded-radius unshadowed firelight pools suffice for outdoor camps, roads, and battles; interior light containment belongs to the dedicated "Interiors & local lighting" visual notebook exploration later.
5. **Hard-switching `sun_towards` from sun to moon at sunset**
   - *Rejected*: Causes a jarring shadow snap in continuous 24h playback. Fading directional radiance and `shadow_strength` smoothly to zero across the twilight handoff band eliminates shadow pops while keeping a single shadow map pass.

## Risks & Open Questions

- **Midnight readability vs atmosphere balance**: Too dark loses faces, heraldry, and side identity; too bright feels like blue-tinted daytime. Mitigated by `--night-floor` A/B variants on the dert review sheet so the owner chooses the exact nocturnal floor directly from visual evidence.
- **Unshadowed point-light wall bleed**: A campfire or lantern placed right against a thin cottage wall can weakly tint the interior/far face of that wall. Mitigated by tuned finite radii (`8.5–12.5 m`) with steep Lagarde quartic falloff and thoughtful prop placement in exterior clearings; documented explicitly for Round 1 scope.
- **5,000-agent GPU cost with many active lights**: `render_bench` and `gfx_bench_5k` have 0 light emitters (fast-exit `point_light_count == 0` -> ~0.00 ms delta), AND we will ALSO benchmark a 5,000-agent night battle with 24 active point lights (braziers + torch-bearers) on `gpc21` to verify real GPU headroom under worst-case midnight combat!
- **Active sibling work (`s-chop-thrust`)**: Keep all edits orthogonal — do not touch `content/render/poses.json`, melee combat rules, or existing fighter weapon rigs (`spearman`, `swordsman`, `rider`, `horseman`).
- **Round 2 readiness**: Keep `FrameAtmosphere` cleanly extensible for Round 2's seasonal ground/foliage tints, wetness/puddle overrides, fog/mist tightening, precipitation particles, and distant lightning flashes without rewriting Round 1 shaders.
