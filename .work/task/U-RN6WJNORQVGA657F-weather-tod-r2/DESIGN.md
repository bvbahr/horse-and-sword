# DESIGN — Weather & Time of Day Round 2: Seasons & Weather/Precipitation (`U-RN6WJNORQVGA657F`)

## 1. Goals & Architectural Invariants

Round 2 builds directly onto Round 1's orthogonal 5-stage `FrameAtmosphere` boundary (`client/atmosphere.pmr`, `D-QWB453AEFXYCXAID`) to add:
1. **Seasons** (`spring`, `summer`, `autumn`, `winter`) — orthogonal palette, solar elevation, foliage species differentiation, ground turf/leaf-litter/frost, and snow-cover modifiers.
2. **Weather & Precipitation** (`clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`) — cloud deck, overcast light/shadow attenuation, analytical valley height-fog, horizon mist veiling, wet-ground puddles with animated raindrop ripples, porous material rain-soak darkening and wet specular sheen, wind intensification, GPU-procedural 3D depth-tested falling rain/snow lit by local point lights, and deterministic distant storm lightning.

### Hard Invariants
- **Exact Unset Parity (`D-V7NZ7OSX5GAO4YUZ`)**: When `--tod`, `--tod-cycle`, `--cloud-cover`, `--night-floor`, `--season`, `--weather`, `--snow-cover`, `--precip-scale`, and `--lightning-scale` are all unset, `FrameAtmosphere` produces identical baseline values to Round 1 (`snow_cover = 0`, `rain_soak = 0`, `height_fog_density = 0`, `sky_haze = 0`, `precip_count = 0`, `lightning_intensity = 0`, `wind_mul = 1.0`, `ground_a/b/dirt = preset.ground_*`, `foliage_*_mul = (1, 1, 1)`, `autumn_mix = 0`, `winter_bareness = 0`, `cloud_cover = -1.0`), and the precipitation pass executes **zero draw calls**.
- **Explicit `--season summer --weather clear` Identity**: Produces the exact same visual baseline as unset (except legacy `cloud_cover = -1.0` stays `-1.0` when both `--tod` and `--cloud-cover` are unset and weather is `clear`).
- **Content Holds Values, Code Holds Mechanisms (`D-IXVTAKKSGLMVXCRF`)**: All season palettes, weather profiles, precipitation box/particle tuning, snow material thresholds, and storm lightning timing live in `content/render/atmosphere.json` with strict schema validation and zero silent fallbacks.
- **Zero Hot-Path Pose Bloat (`L-Q6YLI5KWYQJF77DR`)**: `pose::Instance` remains strictly 60 bytes; `pose::Part` stride and `pose::pose()` hot loops are completely untouched.
- **Strict GLSL Hygiene**: Zero reversed-edge `smoothstep(hi, lo, x)` calls; zero `pow(x, y)` on negative/unclamped `x`; zero unguarded divisions or cross-product degeneracies; every dynamic and config uniform validated via `req_uniform` across all active shader programs (`shadow`, `sky`, `ground`, `block`, `precip`, `post`) and verified on `gritty_lowfi`, `ink_banner`, and `baseline`.
- **5,000-Agent Performance Budget (`L-2ZNWEEULIXXER4L7`)**: `render_bench`, `gfx_bench_5k`, and worst-case `gfx_bench_5k_night` (5k bodies + 24 active point lights + `heavy_rain` / `heavy_snow` / `storm`) stay well inside the 16.67 ms (60 fps) p99 frame budget on `gpc21`.

---

## 2. Explicit Conifer vs Deciduous Foliage (`Surface.Evergreen`)

In `content/render/bodies.json`, trees already separate species by body (`pine_tree`, `oak_tree`, `birch_tree`, `bush`). Rather than guessing species from RGB heuristics in GLSL, we add one explicit surface enum value:
- `client/bodies.pmr`: add `Surface.Evergreen` (`"evergreen"`, code `30u`).
- `content/render/bodies.json`: change `pine_tree` canopy blocks (all 3 LOD tiers) from `"surface": "foliage"` to `"surface": "evergreen"`; keep `oak_tree`, `birch_tree`, and `bush` as `"surface": "foliage"` (`9u`).
- `SHADOW_VERT` and `BLOCK_VERT`: treat `surface == 9u || surface == 30u` identically for wind sway and rustling.
- `BLOCK_FRAG`: share the baseline foliage procedural bough/leaf breakup across `surface == 9u || surface == 30u` (preserving exact summer parity), while branching cleanly on `bool is_evergreen = (surface == 30u)` for seasonal response:
  - **Spring**: deciduous (`9u`) shifts toward bright young emerald/birch shoots (`foliage_deciduous_mul`); evergreen (`30u`) takes a subtle fresh-needle lift (`foliage_evergreen_mul`).
  - **Autumn (`autumn_mix > 0.001`)**: deciduous (`9u`) blends per-tree (`seed_f` + `is_birch_leaf` + `cluster`) across content-driven `autumn_birch_colour` (luminous gold), `autumn_oak_a` (warm amber-ochre), and `autumn_oak_b` (burnt russet-copper), with outer sunlit bough tips turning earliest; evergreen (`30u`) stays deep northern pine green.
  - **Winter (`winter_bareness > 0.001`)**: deciduous (`9u`) shifts to muted wintry marcescent umber/bark (`winter_twig_colour`) with dark branch-silhouette breakup and pale hoarfrost riming on outer clusters (staying 100% opaque rigid blocks per `D-2LJ2I6WHLDORPTKO` — no alpha-cutout overdraw); evergreen (`30u`) remains deep cold spruce green contrasting sharply beneath white snow bough caps.

---

## 3. Content Schema (`content/render/atmosphere.json` & `client/atmosphere.pmr`)

Extend `content/render/atmosphere.json` with 5 strictly validated top-level sections alongside Round 1's `solar`, `lunar`, `sky`, `windows`, `flame`, `lights`, `presets`, `keyframes`:

### 3.1 `seasons` (array of 4 required named records: `spring`, `summer`, `autumn`, `winter`)
| Field | Type / Range | Role |
|---|---|---|
| `name` | `Str` (allowlist, unique, all 4 required) | CLI `--season` lookup key |
| `solar_elev_scale` | `f32` `[0.45, 1.15]` | Scales `solar.peak_elev_rad` when `tod_active` (and adjusts baseline midday elevation gently when `season_active` without `--tod`, while keeping `summer == 1.0` exact identity). Never shifts `sunrise_hour`/`sunset_hour` so all 6 beats stay aligned. |
| `ground_a_mul`, `ground_b_mul`, `ground_dirt_mul` | `Vec3` `[0.2, 2.0]` | Multiplies `preset.ground_a/b/dirt` on CPU (`[1,1,1]` in summer) |
| `heather_colour`, `sedge_colour` | `Vec3` `[0.0, 1.5]` | Seasonal heather/bracken & dry-sedge ground blend targets (`gritty_lowfi` defaults in summer: `[0.26, 0.21, 0.13]`, `[0.36, 0.34, 0.20]`) |
| `fallen_leaves` | `f32` `[0.0, 1.0]` | Scattered ochre/russet fallen-leaf ground fleck intensity in autumn (`0.0` outside autumn) |
| `frost_desat` | `f32` `[0.0, 1.0]` | Cold desaturation of exposed turf/scree in winter (`0.0` outside winter) |
| `foliage_deciduous_mul`, `foliage_evergreen_mul` | `Vec3` `[0.2, 2.0]` | Base seasonal tint multipliers for `Surface.Foliage` and `Surface.Evergreen` |
| `autumn_mix` | `f32` `[0.0, 1.0]` | Deciduous autumn palette blend (`0.0` outside autumn) |
| `autumn_birch_colour`, `autumn_oak_a`, `autumn_oak_b` | `Vec3` `[0.0, 1.5]` | 3-stop deciduous autumn canopy colours |
| `winter_bareness` | `f32` `[0.0, 1.0]` | Deciduous dormant winter twig/hoarfrost transition (`0.0` outside winter) |
| `winter_twig_colour` | `Vec3` `[0.0, 1.5]` | Muted winter deciduous marcescent bark/umber tone |
| `snow_cover` | `f32` `[0.0, 1.0]` | Baseline seasonal snow blanket (`0.0` spring/summer/autumn; `0.72` winter) |
| `wetness_floor` | `f32` `[0.0, 1.0]` | Minimum seasonal ground dampness (`0.0` summer; e.g. `0.32` spring, `0.30` autumn, `0.25` winter) |
| `sky_tint`, `ambient_tint`, `sun_tint` | `Vec3` `[0.5, 1.5]` | Subtle seasonal air/light colour shift (`[1,1,1]` in summer) |
| `hill_snow_mix` | `f32` `[0.0, 1.0]` | Blends distant sky-dome `hill_colour` toward cool snow-frosted ridge grey |
| `saturation_mul` | `f32` `[0.5, 1.5]` | Post-grade seasonal saturation multiplier (`1.0` in summer) |

### 3.2 `weathers` (array of 7 required named records: `clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`)
| Field | Type / Range | Role |
|---|---|---|
| `name` | `Str` (allowlist, unique, all 7 required) | CLI `--weather` lookup key |
| `cloud_cover_add` | `f32` `[-1.0, 1.0]` | Additive cloud deck shift (`0.0` in `clear`) |
| `cloud_cover_min` | `f32` `[0.0, 1.0]` | Minimum cloud deck floor (`0.0` in `clear`, `0.76..0.97` in rain/snow/storm) |
| `fog_range_mul` | `f32` `[0.10, 2.0]` | Scales `fog_start_m` and `fog_end_m` (`1.0` in `clear`, `0.26..0.52` in mist/heavy weather) |
| `fog_density_min` | `f32` `[0.0, 1.0]` | Floor on `fog_density` (`0.0` in `clear`, `0.94..0.98` in mist/blizzard) |
| `fog_colour_tint` | `Vec3` `[0.4, 1.6]` | Tints fog/mist colour (cool slate in rain/storm, pale frost-grey in snow/mist, `[1,1,1]` in clear) |
| `sky_haze` | `f32` `[0.0, 1.0]` | Veils `SKY_FRAG` distant hills & lower horizon into `fog_colour` so silhouettes vanish cleanly into mist/blizzard |
| `height_fog_density` | `f32` `[0.0, 1.0]` | Valley-hugging exponential mist strength (`0.0` in `clear`) |
| `height_fog_base_y_m` | `f32` `[-50.0, 50.0]` | Reference valley floor elevation (`0.0 m`) |
| `height_fog_falloff_m` | `f32` `[1.0, 80.0]` | Scale height $H$ of exponential valley mist (e.g. `7.5 m` in `mist`, `16.0 m` in `heavy_snow`) |
| `height_fog_range_m` | `f32` `[15.0, 600.0]` | Characteristic optical depth distance for height-fog saturation (e.g. `58 m` in `mist`) |
| `key_atten`, `shadow_atten` | `f32` `[0.0, 1.0]` | Direct key and shadow attenuation (tuned jointly with Round 1 overcast attenuation so day never crushes black) |
| `ambient_mul`, `sky_darken` | `f32` `[0.3, 1.5]` | Overcast ambient fill lift/darkening & sky-dome brooding scale |
| `wetness_target` | `f32` `[-1.0, 1.0]` | `-1.0` = unset (keeps `max(preset.wetness, season.wetness_floor)`); else `[0, 1]` ground/material wetness (`0.42` mist, `0.78` light_rain, `0.96` heavy_rain, `1.0` storm) |
| `rain_soak` | `f32` `[0.0, 1.0]` | Extra porous material darkening & wet sheen in `BLOCK_FRAG` (`0.0` in clear/snow, `0.55..1.0` in rain/storm) |
| `snow_cover_add` | `f32` `[0.0, 1.0]` | Additive snow accumulation from snowfall (`0.38` light_snow, `0.85` heavy_snow) |
| `rain_snow_melt` | `f32` `[0.0, 1.0]` | Fraction by which rain melts seasonal winter snow into wet slush (`0.35` light_rain, `0.60` heavy_rain/storm) |
| `wind_mul` | `f32` `[0.0, 4.0]` | Multiplies GPU wind sway/flutter/flame-lean and precipitation slant (`0.55` mist, `1.0` clear, `1.35` light_rain, `2.05` heavy_rain, `2.15` heavy_snow, `2.60` storm) |
| `precip_kind` | `"none" \| "rain" \| "snow"` | Active precipitation particle mode |
| `precip_intensity` | `f32` `[0.0, 1.0]` | Particle density fraction (`0.0` clear/mist; `0.42..1.0` rain/snow/storm); validated `0.0` iff `precip_kind == "none"` |
| `lightning_enabled` | `bool` | Enables deterministic storm lightning (`true` only in `storm`) |
| `exposure_mul`, `saturation_mul`, `contrast_mul` | `f32` `[0.4, 1.6]` | Subtle post-process weather grading multipliers (`1.0` in `clear`) |

### 3.3 `precipitation`, `lightning`, and `snow` Sections
- **`precipitation`**: `max_particles` (`256..16384`, `6000`), dual-shell wrapping box sizes (`near_box_xz_m = 34.0`, `near_box_y_m = 18.0`, `far_box_xz_m = 72.0`, `far_box_y_m = 28.0`, `near_fraction = 0.58`), `near_fade_m = 1.8`, rain params (`rain_speed_mps = 15.5`, `rain_wind_scale = 1.45`, `rain_width_m = 0.015`, `rain_length_m = 0.52`, `rain_alpha = 0.36`, `rain_colour = [0.76, 0.82, 0.90]`), snow params (`snow_speed_mps = 1.65`, `snow_wind_scale = 1.25`, `snow_sway_m = 0.55`, `snow_size_m = 0.044`, `snow_alpha = 0.78`, `snow_colour = [0.92, 0.95, 0.99]`), `point_light_gain = 1.35`. Validation enforces `near_box_xz_m < far_box_xz_m`, `near_box_y_m < far_box_y_m`.
- **`lightning`**: `interval_s = 6.5`, `first_strike_s = 1.8`, `double_gap_s = 0.15`, `decay_s = 0.18`, `second_weight = 0.62`, `azimuth_deg = 32.0`, `azimuth_step_deg = 47.0`, `sky_boost = 1.55`, `ambient_boost = 0.58`, `key_boost = 0.42`, `colour = [0.78, 0.87, 1.0]`. Validation enforces `double_gap_s < interval_s * 0.5` and `first_strike_s < interval_s`.
- **`snow`**: `albedo = [0.84, 0.88, 0.93]`, `roof_threshold_y = 0.26`, `foliage_threshold_y = 0.22`, `stone_threshold_y = 0.48`, `figure_threshold_y = 0.66`, `figure_max_weight = 0.26`, `sparkle_strength = 0.28`, `rain_darkening = 0.22`.

---

## 4. 5-Stage `compose_frame` Composition & Edge-Case Precedence

```
compose_frame(atmo, preset, overrides, clock_s, atmo_time_s) -> FrameAtmosphere
```

1. **Stage 1 & 2 (Baseline or ToD)**:
   - Resolve `season` (`overrides.season` index or default `"summer"` index) and `weather` (`overrides.weather` index or default `"clear"` index).
   - `season_active = (overrides.season != none)` and `weather_active = (overrides.weather != none)`.
   - When `tod_active`: evaluate `sampled_tod_atmo` using `solar_elev_scale = season.solar_elev_scale` on `solar.peak_elev_rad` (leaving `sunrise_hour`, `sunset_hour`, and twilight handoff angles untouched so all 6 beats stay aligned!).
   - When `not tod_active`: evaluate `baseline_atmo`. If `season.solar_elev_scale != 1.0` (e.g. `--season winter` without `--tod`), adjust `solar_dir` / `key_dir` / `shadow_dir` elevation cleanly by `asin(clamp(sun.y, -1, 1)) * season.solar_elev_scale` clamped to `>= shadow_min_elev_rad` while preserving azimuth! (When `summer`, `scale == 1.0` -> bit-exact `preset.sun_towards`.)
2. **Stage 3 (Season & Weather Composition)**:
   - **Ground palette**: `ground_a = preset.ground_a * season.ground_a_mul`, `ground_b = preset.ground_b * season.ground_b_mul`, `ground_dirt = preset.ground_dirt * season.ground_dirt_mul`.
   - **Snow cover & rain melt**:
     - `raw_snow = clamp((season.snow_cover * (1.0 - weather.rain_snow_melt)) + weather.snow_cover_add, 0.0, 1.0)`.
     - Notice: `winter + clear` = `0.72`; `winter + heavy_snow` = `1.0`; `summer + light_snow` = `0.38`; `summer + heavy_snow` = `0.85`; `winter + heavy_rain` = `0.72 * 0.40 = 0.29` (slushy thawing snow + wet muddy ruts!).
   - **Wetness & rain soak**:
     - Base wetness: `if weather.wetness_target >= 0.0 then weather.wetness_target else max(preset.wetness, season.wetness_floor)`.
     - `rain_soak = weather.rain_soak` (strictly `0.0` in `clear`/`mist`/`snow`).
   - **Cloud deck**:
     - If `(weather.cloud_cover_add != 0.0) or (weather.cloud_cover_min > 0.0)`: promote legacy `base.cloud_cover < 0.0` to neutral `0.52` before computing `clamp(max(base_c + weather.cloud_cover_add, weather.cloud_cover_min), 0.0, 1.0)`.
     - Otherwise keep `base.cloud_cover` (so `clear` without `--tod`/`--cloud-cover` preserves `-1.0` legacy deck!).
   - **Sky, ambient, sun, fog, distant hills**:
     - Tint `sky_zenith`, `sky_horizon`, `cloud_colour` by `season.sky_tint * weather.sky_darken`.
     - Tint `ambient_above`, `ambient_below` by `season.ambient_tint * weather.ambient_mul`.
     - Tint `key_colour` by `season.sun_tint` (for daylight) and attenuate key/shadow by weather `key_atten`/`shadow_atten` alongside Stage 4 overcast attenuation.
     - Fog: `fog_start_m = max(1.0, base.fog_start_m * weather.fog_range_mul)`, `fog_end_m = max(fog_start_m + 10.0, base.fog_end_m * weather.fog_range_mul)`, `fog_density = max(base.fog_density, weather.fog_density_min)`, `fog_colour = base.fog_colour * weather.fog_colour_tint`.
     - Height fog: copy `height_fog_density`, `height_fog_base_y_m`, `inv_falloff = 1.0 / height_fog_falloff_m`, `inv_range = 1.0 / height_fog_range_m`.
     - Distant hill snow frost: blend `hill_colour` toward `mix(sky_horizon, snow.albedo * ambient_luma_scale, 0.65)` by `max(season.hill_snow_mix, snow_cover * 0.60)`.
   - **Storm Lightning** (evaluated from continuous `atmo_time_s` when `weather.lightning_enabled`):
     - `evaluate_lightning(atmo.lightning, atmo_time_s)` -> `(intensity in [0, 1], azimuth_dir_xz)`.
     - Scaled by `overrides.lightning_scale orelse 1.0` in Stage 4.
     - When `lightning_intensity > 0.001`: adds `lightning.colour * lightning_intensity * lightning.ambient_boost` to `ambient_above` (and `0.45x` to `ambient_below`) and boosts `sky_horizon` slightly, while passing `(sky_haze, lightning_intensity * lightning.sky_boost, l_az.x, l_az.z)` to `SKY_FRAG` for a localized backlit storm-cloud sheet glow!
3. **Stage 4 (Explicit CLI Overrides)**:
   - `--cloud-cover` overrides `cloud_cover`.
   - `--night-floor` scales night ambient & moonlight identically to Round 1.
   - `--snow-cover` overrides `snow_cover = clamp(forced, 0.0, 1.0)` directly (and updates `hill_snow_mix`).
   - `--precip-scale` scales `precip_intensity` (`0.0` sets `precip_count = 0`, disabling Pass 2d cleanly).
   - `--lightning-scale` scales `lightning_intensity` (`0.0` disables storm flashes cleanly).
   - Overcast attenuation: `overcast = smoothstep(0.55, 1.0, max(cloud_cover, 0.0))` when `tod_active or cloud_overridden or weather_active`; combines with `weather.key_atten` and `weather.shadow_atten`.
   - Star occlusion: heavy clouds/haze dim `star_intensity` naturally (`star_intensity * (1.0 - smoothstep(0.45, 0.92, max(cloud_cover, 0.0))) * (1.0 - weather.sky_haze * 0.85)`) so stars don't shine brightly through a solid rainstorm deck!
4. **Stage 5 (Derived Uniforms & Precipitation Count)**:
   - Recompute `env_ground_scale`, `env_cloud_amp`, `sheen_energy` from final composed luminance (clamped cleanly so midnight + storm stays readable and midday clear stays `1.0`).
   - Compute `precip_count`: `0` when `precip_kind == None` or `effective_precip <= 0.001`, else `clamp(int(round(min(effective_precip, 1.0) * f32(atmo.precipitation.max_particles))), 1, atmo.precipitation.max_particles)`.
   - Compose `exposure`, `saturation`, `contrast`, `vignette`, `grain` multiplying `season.saturation_mul` and `weather.*_mul`.

---

## 5. Shader Designs & GL State Contracts

### 5.1 Analytical Height-Hugging Valley Mist (`GROUND_FRAG` & `BLOCK_FRAG`)
Shared helper `apply_fog(col, world, eye, dist, fog_colour, fog_range, fog_density, height_fog, sun_colour, sun_towards, sun_scatter)` where `height_fog = vec4(density, base_y, inv_falloff, inv_range)`:
- Standard distance haze: `haze = pow(clamp((dist - fog_range.x) / max(fog_range.y - fog_range.x, 1.0), 0.0, 1.0), 1.15) * fog_density`.
- When `height_fog.x > 0.001`:
  - `h0 = max(eye.y - height_fog.y, 0.0)`, `h1 = max(world.y - height_fog.y, 0.0)`, `dh = h1 - h0`.
  - `k = height_fog.z` (`1.0 / falloff_m > 0`).
  - `avg_exp = (abs(dh) < 0.01) ? exp(-0.5 * (h0 + h1) * k) : ((exp(-h0 * k) - exp(-h1 * k)) / (dh * k))`.
  - `tau = height_fog.x * avg_exp * (dist * height_fog.w)`.
  - `hfog = 1.0 - exp(-clamp(tau, 0.0, 12.0))`.
  - `total_haze = 1.0 - (1.0 - haze) * (1.0 - hfog)`.
- Guaranteed exact identity to Round 1 when `height_fog.x == 0.0`, $C^\infty$ smooth across `dh == 0`, zero division hazard, zero banding.

### 5.2 `SKY_FRAG` Weather Horizon Veiling & Backlit Storm-Cloud Lightning
- New dynamic uniforms: `fog_colour` (vec3), `sky_weather` (`vec4(sky_haze, lightning_sky, light_az_x, light_az_z)`), `lightning_colour` (vec3).
- When `sky_weather.y > 0.001`: compute localized azimuth alignment `l_align = pow(clamp(dot(d_az, sky_weather.zw) * 0.5 + 0.5, 0.0, 1.0), 6.0)` and vertical storm-cloud band `smoothstep(0.02, 0.32, dir.y) * (1.0 - smoothstep(0.36, 0.85, dir.y))`, adding backlit cloud-sheet luminescence modulated by the cloud field (`cloud_alpha` / overcast deck) so the storm clouds themselves flash from within rather than washing out the whole screen.
- When `sky_weather.x > 0.001`: veil the distant hills (`ridge1`/`ridge2`) and lower horizon band (`exp(-max(dir.y, 0.0) * 12.0) * smoothstep(-0.04, 0.02, dir.y)`) toward `fog_colour` proportional to `sky_weather.x`, eliminating any seam between mist-obscured terrain and distant sky ridges.

### 5.3 `GROUND_FRAG` Seasonal Turf, Snowdrifts & Animated Rain Puddles
- Promote `ground_a`, `ground_b`, `ground_dirt` to per-frame dynamic uniforms in `GroundUniforms`.
- Add `ground_season` (`vec4(snow_cover, fallen_leaves, frost_desat, precip_rain)`), `ground_heather` (vec3), `ground_sedge` (vec3), `snow_albedo` (vec3), `snow_sparkle` (f32), `height_fog` (vec4), `atmo_time_s` (f32).
- **Autumn fallen leaves** (`fallen_leaves > 0.001 && close/mid_detail > 0.01`): crisp mottled golden-ochre and copper-russet leaf specks scattered across grass and road verges (weighted away from active wheel ruts and bare steep scree).
- **Winter frost & snowdrifts** (`snow_cover > 0.001`, applied cleanly across `style_mode == 4` AND stylized modes 1/2/3/5):
  - Suppress standing puddles cleanly under snow: `puddle *= (1.0 - smoothstep(0.25, 0.65, snow_cover))`.
  - Natural snow mask: combines `snow_cover`, gentle-slope adhesion `1.0 - smoothstep(0.16, 0.40, slope)` (leaving steep craggy slate exposed), low-frequency drift undulation (`n1.x`, `n2.x`), and cart-road rut clearing (parallel dark muddy/slushy wheel tracks cut through the snow blanket!).
  - Softens terrain micro-bump under snow (`1.0 - snow_mask * 0.72`), shifts albedo smoothly to `snow_albedo` (cool off-white `[0.84, 0.88, 0.93]`) with subtle sunlit micro-crystal glint when `close_detail > 0.01 && key_visibility > 0.15`.
- **Expanded rain puddles & animated ripples** (`style_mode == 4`, `wetness > 0.50`):
  - Keep close-up wheel-rut puddles, AND when `wetness > 0.66`, allow shallow puddles in flat low hollows (`damp_hollow * flat_ok * (1.0 - smoothstep(12.0, 72.0, dist))`) so courtyards and meadows glisten in heavy rain and storm.
  - When `puddle > 0.01 && ground_season.w > 0.01` (`precip_rain`): add 2 offset cellular concentric expanding ring ripples (`sin(r * 28.0 - phase * 6.28318)`) into `puddle_n` using `atmo_time_s`, producing live raindrop rings on puddles at 30 fps!

### 5.4 `BLOCK_FRAG` Seasonal Foliage, Rain Soak & Snow Accumulation
- Add dynamic uniforms: `foliage_deciduous_mul` (vec3), `foliage_evergreen_mul` (vec3), `autumn_birch` (vec3), `autumn_oak_a` (vec3), `autumn_oak_b` (vec3), `winter_twig` (vec3), `season_params` (`vec4(autumn_mix, winter_bareness, snow_cover, rain_soak)`), `height_fog` (vec4), plus static config uniforms from `atmo.snow` (`snow_albedo`, `snow_thresh = vec4(roof_y, foliage_y, stone_y, figure_y)`, `snow_params = vec3(figure_max_weight, sparkle_strength, rain_darkening)`).
- Promote `ground_dirt` in `BlockUniforms` so winter/autumn lower-boot mud splatter matches seasonal ground soil!
- **Per-frame GPU wind scaling**: cache `env_gust` and `env_cloth` uniform locations on `ShadowUniforms` and `BlockUniforms`, store base `idle.wind`/`idle.environment` on `Renderer`, and upload `base_scale * frame_atmo.wind_mul` per frame (zero double-scaling; `--wind-scale 0` still yields `0.0`!).
- **Rain soak (`rain_soak > 0.001`)**:
  - Porous materials (`1u..3u, 5u..8u, 10u, 12u..14u, 19u..23u`) darken smoothly by `1.0 - rain_darkening * rain_soak * soak_factor` (`0.65..1.0` per surface class) while metals/faces/emissives stay un-darkened; exposed upward surfaces (`n_geom.y > 0.10`) tighten roughness smoothly for rain sheen.
- **Snow accumulation (`snow_cover > 0.001`)**:
  - Excluded on `Face (0u)`, `Skin (15u)`, `Marker (17u)`, `Standard (18u)`, `Window (24u)`, `Ember (25u)`, `Flame (26u)`, `Lantern (27u)`, `Opening (28u)`, `WindowHearth (29u)`.
  - Per-surface upward threshold from `snow_thresh` + spatial noise breakup (`fbm3(world.xz * 0.48 + seed)`):
    - Roofs (`21u, 22u`): thick snow drift blanket (`n_geom.y > roof_threshold_y`, modulated by roof slope so steep 50° northern roofs shed slightly more near eaves).
    - Foliage (`9u, 30u`): crisp snow pillows resting on upper boughs (`n_geom.y > foliage_threshold_y`, thicker on evergreen `30u` boughs).
    - Stone/Masonry/Timber/Wood (`5u, 10u, 20u, 23u`): snow caps along horizontal tops, stone wall copings, parapet ledges, fence rails (`n_geom.y > stone_threshold_y`).
    - Figures, cloth, leather, armor, horses (`1u..4u, 6u..8u, 11u..14u, 16u`): restrained dusting ONLY on top-most shoulders/helmets/horse-backs (`n_geom.y > figure_threshold_y`, capped at `figure_max_weight * snow_cover` so West crimson/gold and East blue/steel heraldry stays 100% legible!).
  - Snow-covered regions blend `col -> snow_albedo`, `metalness -> 0.0`, `roughness -> 0.72` (soft matte powdery snow).

### 5.5 GPU-Procedural 3D Precipitation Pass (`PRECIP_VERT` + `PRECIP_FRAG`, Pass 2d)
- **Zero VBO, Zero CPU particle loop**: draws `gl::draw_arrays_instanced(gl::TRIANGLES, 0, 6, precip_count)` using `r.empty_vao` inside Pass 2d (immediately after opaque blocks, BEFORE `r.resolve()` and `POST_FRAG`).
- **Exact GL State Isolation**:
  - Skip Pass 2d completely when `frame_atmo.precip_count <= 0` (0.00 ms cost in `clear`/`mist`!).
  - Before draw:
    - `gl::draw_buffer(gl::COLOR_ATTACHMENT0)` so `out_gbuf` (`COLOR_ATTACHMENT1`) is NEVER modified (preserving `ink_banner` outlines).
    - `gl::enable(gl::DEPTH_TEST)`, `gl::depth_mask(0)` so buildings, trees, hills, and soldiers occlude rain/snow naturally without corrupting depth.
    - `gl::enable(gl::BLEND)`, `gl::blend_func_separate(gl::SRC_ALPHA, gl::ONE_MINUS_SRC_ALPHA, gl::ZERO, gl::ONE)` so `out_colour.a` (UI marker coverage for `POST_FRAG`) is preserved bit-for-bit (`0 * src_a + 1 * dst_a = dst_a`).
    - `gl::disable(gl::CULL_FACE)` during Pass 2d, then restore `gl::enable(gl::CULL_FACE)`, `gl::disable(gl::BLEND)`, `gl::depth_mask(1)`, and `gl::draw_buffers(2, &[COLOR_ATTACHMENT0, COLOR_ATTACHMENT1])` immediately after!
- **Dual-Shell Camera-Anchored World Wrapping (`PRECIP_VERT`)**:
  - Deterministic hash per `gl_InstanceID` assigns particle to Near shell (`id < near_count`, `34 × 18 × 34 m`) or Far shell (`72 × 28 × 72 m`) and 3D initial phase `(h0, h1, h2)` + size/speed variance `h3`.
  - **World-locked wrapping**: `box_min = eye - box_size * 0.5`; raw world position `p_raw = seed * box_size + vel * atmo_time_s + snow_flutter`; wrapped `world_pos = mod(p_raw - box_min, box_size) + box_min` (using `fract((p_raw - box_min) / box_size) * box_size + box_min` — guaranteed inside `[box_min, box_min + box_size)` with zero negative-mod artifacts!).
  - **Smooth boundary & near-lens fades**: edge fade from normalized box coordinates `[0, 1]` via `min(u, 1.0 - u)` smoothed over `0.12` (so particles never pop at box walls), plus near-camera fade `smoothstep(near_fade_m * 0.5, near_fade_m, cam_dist)` (no giant streaks/flakes slamming across the lens).
  - **Billboarding**:
    - **Rain**: velocity-aligned streak (`up = -normalize(vel)`). Guard `side_raw = cross(to_cam, up)`: if `dot(side_raw, side_raw) < 1e-4` (looking straight along fall vector), fall back cleanly to `cam_right` and shorten streak gracefully (`sin_angle = clamp(length(side_raw), 0.15, 1.0)`). Distance-aware minimum angular width keeps streaks anti-aliased and legible across near & far shells.
    - **Snow**: camera-facing billboard (`cam_right_unit`, `cam_up_unit`) with gentle per-flake tumble rotation and sinusoidal horizontal wind flutter (`snow_sway_m`).
  - **Per-Particle Lighting + Local Point Lights (Vertex Stage!)**:
    - Base light: `ambient_above * 0.72 + sky_horizon * 0.34 + key_colour * 0.42`.
    - Loop over `point_light_count` (0..24) ONCE per particle vertex (NOT per pixel!): rain streaks & snowflakes drifting through campfire/brazier/lantern/torch light glow warm golden-amber in the dark!
    - Apply height+distance fog attenuation to particle alpha so distant rain/snow melts seamlessly into mist/fog.
- **`PRECIP_FRAG`**:
  - Rain (`precip_kind == 1`): smooth tapered streak profile `(1 - u^2)` horizontally and soft-ended teardrop vertical fade.
  - Snow (`precip_kind == 2`): soft crystalline circular/6-lobe flake disc with bright soft core and feathered rim.
  - Output `vec4(v_colour, v_alpha)`.

---

## 6. CLI Interface & Study Scenarios

### CLI Overrides (`client/main.pmr`)
- `--season <name>`: `spring`, `summer`, `autumn`, `winter`; empty `""` keeps summer baseline (`BadSeason`).
- `--weather <name>`: `clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`; empty `""` keeps clear baseline (`BadWeather`).
- `--snow-cover <f32>`: `0.0..1.0` (`-1.0` = unset; `BadSnowCover`).
- `--precip-scale <f32>`: `0.0..2.5` (`-1.0` = unset / `1.0`; `0.0` disables particles; `BadPrecipScale`).
- `--lightning-scale <f32>`: `0.0..2.0` (`-1.0` = unset / `1.0`; `0.0` disables storm flashes; `BadLightningScale`).

### Study Scenario (`weather_study` + `cameras/weather_study.json`)
- Locked 12 s camera (`sway_m: 0.0`) on rolling valley terrain (`relief_scale: 1.0`) right beside the wheel-rutted cart road:
  - Foreground cart-road ruts (close-up rain puddles with ripples & winter slush tracks through snow).
  - West armored swordsman + warhorse + banner standard + East spearman beside the road (wet steel/cloth sheen, snow-dusted shoulders, heraldry legibility under rain/blizzard/mist).
  - Thatch cottage, slate-shingled town hall, dry-stone wall, campfire hearth, iron brazier, lantern post in midground.
  - Mixed `oak_tree`, `birch_tree`, `pine_tree`, `bush`, and `boulder` framing the midground and rolling background hillside (showing evergreen vs deciduous seasonal shifts + valley mist pooling against the rising hills).
- Reuses `tod_hamlet` (hamlet square + night lights), `terrain_showcase` (valley panorama), `render_bench`, `gfx_bench_5k`, and `gfx_bench_5k_night` (5,000-agent worst-case benchmarks).
