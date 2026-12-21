# DESIGN — Weather & Time of Day Round 2: Seasons & Weather/Precipitation (`U-RN6WJNORQVGA657F`)

*(Revised to incorporate all `6.3-astra medium` Plan+Design review findings: B1–B7, I1–I10, M1–M4.)*

## 1. Goals & Architectural Invariants

Round 2 builds onto Round 1's orthogonal 5-stage `FrameAtmosphere` boundary (`client/atmosphere.pmr`, `D-QWB453AEFXYCXAID`) to add:
1. **Seasons** (`spring`, `summer`, `autumn`, `winter`) — orthogonal ground/foliage/air palette, mild solar peak elevation scaling, explicit conifer vs deciduous foliage differentiation, autumn leaf litter, winter frost/marcescence, and snow accumulation.
2. **Weather & Precipitation** (`clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`) — cloud deck promotion and attenuation, exact piecewise analytical valley height-fog, horizon mist veiling, rain-gated low-hollow puddles with animated concentric raindrop ripples, porous material rain-soak darkening and wet sheen, unified GPU wind intensification, GPU-procedural 3D depth-tested falling rain/snow with per-particle point-light illumination, and deterministic double-pulse distant storm lightning.

### Acceptance Invariants
- **Exact Unset & Neutral Parity (`D-V7NZ7OSX5GAO4YUZ`)**:
  - Neutrality is defined by **effective season/weather state** (not merely whether CLI tokens were passed). Unset (`--season "" --weather ""`) and explicit `--season summer --weather clear` resolve to the identical neutral state.
  - Under neutral season & weather (including existing Round 1 `--tod` and `--cloud-cover` combinations, and existing wet styles such as `gritty_dark_iron` with `wetness = 0.95`):
    - `FrameAtmosphere` preserves Round 1's exact outputs (`cloud_cover = -1.0` when `--tod` and `--cloud-cover` are unset; `env_ground_scale = 1.0` and `sheen_energy = 1.0` when `not tod_active`; `fog_start_m`/`fog_end_m` untouched when `fog_range_mul == 1.0`; Round 1 star visibility unchanged; `snow_cover = 0`, `rain_soak = 0`, `height_fog_density = 0`, `sky_haze = 0`, `precip_count = 0`, `lightning_intensity = 0`, `wind_mul = 1.0`).
    - Pass 2d precipitation executes **zero draw calls** (`precip_count == 0`).
    - Deterministic renders across all 6 visual styles, a pine-containing scene, and `gritty_dark_iron` produce **zero differing pixels** (identical lossless hashes) against Round 1 `main` (`51de02b`).
- **Content Holds Values, Code Holds Mechanisms (`D-IXVTAKKSGLMVXCRF`)**: All season palettes, weather profiles, snow/rain material parameters, neutral promoted cloud cover, precipitation geometry/lighting/fade constants, ripple parameters, and lightning parameters live in `content/render/atmosphere.json` with strict load-time validation and zero silent fallbacks. Code holds only structural mechanisms, unit conversions, and numerical safety epsilons.
- **Zero Hot-Path Pose Bloat (`L-Q6YLI5KWYQJF77DR`)**: `pose::Instance` remains strictly 60 bytes; `pose::Part` stride and `pose::pose()` hot loops are unchanged (verified by `p_pose_pose` stack/code comparison against `main`).
- **Scoped GLSL Hygiene & Uniform Enforcement**:
  - All new and modified GLSL shaders/expressions strictly avoid reversed-edge `smoothstep(hi, lo, x)`, `pow(x, y)` on potentially negative/unclamped `x`, and unguarded divisions or degenerate cross products. (Pre-existing untouched baseline expressions are not silently altered during this task.)
  - All per-frame dynamic uniforms and all Round 1 / Round 2 config uniforms across `shadow`, `sky`, `ground`, `block`, `precip`, and `post` are validated via `req_uniform` at `Renderer.open` and smoke-tested live across all 6 styles.
- **5,000-Agent Performance Target (`L-2ZNWEEULIXXER4L7`)**: Measured 3-repeat interleaved `gpc21` benchmarks (`1920×1080`, 4× MSAA) confirm negligible neutral-path overhead and keep `render_bench`, `gfx_bench_5k`, and matched full-detail `gfx_bench_5k_night` weather workloads (`clear`, `heavy_rain`, `storm`, `winter + heavy_snow`, `winter + heavy_rain`, plus `--precip-scale 0` paired deltas and max-particle stress) well inside the 16.67 ms (60 fps) p99 frame budget.

---

## 2. Explicit Conifer vs Deciduous Foliage (`Surface.Evergreen`)

- `client/bodies.pmr`: add `Surface.Evergreen` (`"evergreen"`, code `30u`).
- `content/render/bodies.json`: change `pine_tree` foliage blocks across all 3 LOD forms from `"surface": "foliage"` to `"surface": "evergreen"`. Keep `oak_tree`, `birch_tree`, and `bush` as `"surface": "foliage"` (`9u`).
- **Shared Foliage Classification (`B1`)**: Define `bool is_foliage = (surface == 9u || surface == 30u);` and use it everywhere foliage is currently handled:
  1. `SHADOW_VERT` wind sway/rustle
  2. `BLOCK_VERT` wind sway/rustle
  3. `BLOCK_FRAG` foliage material block
  4. `BLOCK_FRAG` mud-splatter exclusion (`!is_foliage`)
  5. `BLOCK_FRAG` backlit translucency green-yellow tint (`is_foliage ? (col * vec3(1.22, 1.32, 0.72)) : col`)
  - Keep `is_arch_surface = (surface >= 19u && surface <= 29u)` unchanged so `30u` is never mistaken for architecture.
  - Differentiate `bool is_evergreen = (surface == 30u)` **only** inside active seasonal adjustments (`foliage_*_mul`, `autumn_mix`, `winter_bareness`, and snow load), guaranteeing exact summer parity for pines.

---

## 3. Six-Mode Style Matrix (`B2`, `D-V7NZ7OSX5GAO4YUZ`)

When neutral (`season` & `weather` & overrides all neutral), every style retains its exact existing shader path verbatim. When active:

| Feature | `baseline (0)` | `diorama (1)` / `voxel (2)` / `ink (3)` / `pastel (5)` | `gritty (4)` |
|---|---|---|---|
| **Sky haze & horizon mist** | Horizon gradient blends toward `fog_colour` by `sky_haze` | Hills + lower sky band veil into `fog_colour` by `sky_haze` | Hills + lower sky band veil into `fog_colour` by `sky_haze` |
| **Storm sheet lightning** | Soft localized sky-dome flash + ambient boost | Localized storm-cloud sheet glow + ambient boost | Localized storm-cloud sheet glow + ambient boost |
| **Seasonal ground colours** | CPU-blended `ground_a` | CPU-blended `ground_a/b/dirt` + lightweight common snow mask | Full moorland palette, seasonal heather/sedge, autumn leaf litter, drifting snow with muddy road ruts & crystal glint |
| **Rain puddles & ripples** | Not applicable (flat baseline) | Wet darkened surfaces + overcast lighting (no PBR mirrors) | Wheel-rut puddles + rain-gated (`rain_soak > 0.01`) low-hollow field pools + animated concentric raindrop ripples |
| **Seasonal foliage & snow on blocks** | Common `is_foliage` seasonal tint/autumn/winter + common snow & rain-soak overlay | Common `is_foliage` seasonal tint/autumn/winter + common snow & rain-soak overlay | Detailed leaf-cluster seasonal shifts + PBR rain-soak darkening/roughness + detailed snow accumulation |
| **Height-hugging valley mist** | Piecewise height-fog combined with baseline linear haze when `height_fog.x > 0.001` | Piecewise height-fog combined with distance haze | Piecewise height-fog combined with distance haze |
| **3D Precipitation (Pass 2d)** | Active when `precip_count > 0` | Active when `precip_count > 0` (`out_gbuf` untouched -> `ink` outlines intact) | Active when `precip_count > 0` |

All 6 visual styles are smoke-tested live on GPU with active weather (`storm` and `winter + heavy_snow`) to verify uniform liveness, zero GL errors, and clean rendering.

---

## 4. Content Schema & Strict Validation (`B6`, `I6`)

Extend `content/render/atmosphere.json` with 5 new top-level sections, all parsed with `reader::Reader` (`section.finish()` rejecting unknown keys, strict range/finiteness checks, duplicate checks, and required allowlists). Also extend `sky` with `neutral_cloud_cover` (`0.0..1.0`, default `0.52`, used only when a non-clear weather promotes a legacy `-1.0` cloud deck) and `hill_snow_scale` (`0.0..1.0`, default `0.60`, snow-cover contribution to distant ridge frosting).

### 4.1 `seasons` (4 required unique records: `spring`, `summer`, `autumn`, `winter`)
| Field | Bounds / Validation Contract |
|---|---|
| `name` | Non-empty, unique, in `["spring", "summer", "autumn", "winter"]`, all 4 required |
| `solar_elev_scale` | `[0.45, 1.15]`; cross-validated `solar.peak_elev_deg * solar_elev_scale <= 85.0` (strictly below zenith) and `>= solar.shadow_min_elev_deg` |
| `ground_a_mul`, `ground_b_mul`, `ground_dirt_mul` | `Vec3` each component `[0.2, 2.0]` |
| `heather_colour`, `sedge_colour` | `Vec3` `[0.0, 1.5]` |
| `fallen_leaves` | `[0.0, 1.0]` |
| `frost_desat` | `[0.0, 1.0]` |
| `foliage_deciduous_mul`, `foliage_evergreen_mul` | `Vec3` `[0.2, 2.0]` |
| `autumn_mix` | `[0.0, 1.0]` |
| `autumn_birch_colour`, `autumn_oak_a`, `autumn_oak_b` | `Vec3` `[0.0, 1.5]` |
| `winter_bareness` | `[0.0, 1.0]`; cross-validated `autumn_mix + winter_bareness <= 1.0` |
| `winter_twig_colour` | `Vec3` `[0.0, 1.5]` |
| `snow_cover` | `[0.0, 1.0]` |
| `wetness_floor` | `[0.0, 1.0]` |
| `sky_tint`, `ambient_tint`, `sun_tint` | `Vec3` `[0.5, 1.5]` |
| `hill_snow_mix` | `[0.0, 1.0]` |
| `saturation_mul` | `[0.5, 1.5]` |
| **`summer` identity check** | Load-time check verifies `summer` is exact neutral identity (`solar_elev_scale == 1.0`, `*_mul == [1,1,1]`, `*_tint == [1,1,1]`, `fallen_leaves == 0`, `frost_desat == 0`, `autumn_mix == 0`, `winter_bareness == 0`, `snow_cover == 0`, `wetness_floor == 0`, `hill_snow_mix == 0`, `saturation_mul == 1.0`) |

### 4.2 `weathers` (7 required unique records: `clear`, `mist`, `light_rain`, `heavy_rain`, `light_snow`, `heavy_snow`, `storm`)
| Field | Bounds / Validation Contract |
|---|---|
| `name` | Non-empty, unique, in `["clear", "mist", "light_rain", "heavy_rain", "light_snow", "heavy_snow", "storm"]`, all 7 required |
| `cloud_cover_add` | `[-1.0, 1.0]` |
| `cloud_cover_min` | `[0.0, 1.0]` |
| `fog_range_mul` | `[0.10, 2.0]` |
| `fog_density_min` | `[0.0, 1.0]` |
| `fog_colour_tint` | `Vec3` `[0.4, 1.6]` |
| `sky_haze` | `[0.0, 1.0]` |
| `height_fog_density` | `[0.0, 1.0]` |
| `height_fog_base_y_m` | `[-50.0, 50.0]` |
| `height_fog_falloff_m` | `[1.0, 80.0]` |
| `height_fog_range_m` | `[15.0, 600.0]` |
| `key_atten`, `shadow_atten` | `[0.0, 1.0]` |
| `ambient_mul`, `sky_darken` | `[0.3, 1.5]` |
| `wetness_target` | Exact sentinel `-1.0` (unset) OR `[0.0, 1.0]` (any value in `(-1.0, 0.0)` rejected!) |
| `rain_soak` | `[0.0, 1.0]` (cross-checked: must be `0.0` when `precip_kind == "snow"`) |
| `snow_cover_add` | `[0.0, 1.0]` (cross-checked: must be `0.0` when `precip_kind == "rain"`) |
| `rain_snow_melt` | `[0.0, 1.0]` (cross-checked: must be `0.0` when `precip_kind == "snow"`) |
| `wind_mul` | `[0.0, 4.0]` |
| `precip_kind` | One of `"none"`, `"rain"`, `"snow"` |
| `precip_intensity` | `[0.0, 1.0]`; cross-checked `precip_kind == "none"` iff `precip_intensity == 0.0` |
| `lightning_enabled` | `bool` (cross-checked: `false` on `clear`) |
| `exposure_mul`, `saturation_mul`, `contrast_mul` | `[0.4, 1.6]` |
| **`clear` identity check** | Load-time check verifies `clear` is exact neutral identity (`cloud_cover_add == 0`, `cloud_cover_min == 0`, `fog_range_mul == 1`, `fog_density_min == 0`, `fog_colour_tint == [1,1,1]`, `sky_haze == 0`, `height_fog_density == 0`, `key_atten == 1`, `shadow_atten == 1`, `ambient_mul == 1`, `sky_darken == 1`, `wetness_target == -1.0`, `rain_soak == 0`, `snow_cover_add == 0`, `rain_snow_melt == 0`, `wind_mul == 1`, `precip_kind == "none"`, `precip_intensity == 0`, `lightning_enabled == false`, post muls `== 1`) |

### 4.3 `precipitation`, `lightning`, and `snow` Sections
- **`precipitation`**:
  - `max_particles` (`int`, `[256, 16384]`, default `4800`), `max_point_lights` (`int`, `[0, 24]`, default `8` — top-N nearest lights evaluated in `PRECIP_VERT` for bounded vertex cost, `I9`).
  - `near_box_xz_m` (`[10.0, 80.0]`, `34.0`), `near_box_y_m` (`[6.0, 40.0]`, `18.0`), `far_box_xz_m` (`[20.0, 140.0]`, `72.0`), `far_box_y_m` (`[10.0, 60.0]`, `28.0`); validated `near_box_xz_m < far_box_xz_m`, `near_box_y_m < far_box_y_m`.
  - `near_fraction` (`[0.1, 0.9]`, `0.58`), `near_fade_m` (`[0.5, 6.0]`, `1.8`; validated `near_fade_m < near_box_xz_m * 0.35` and `< near_box_y_m * 0.35`), `edge_fade_frac` (`[0.04, 0.30]`, `0.14`).
  - `max_effective_wind_scale` (`[1.0, 8.0]`, `4.2` — caps `idle.environment.scale * weather.wind_mul` to prevent extreme 16× displacement, `I1`).
  - Rain: `rain_speed_mps` (`[6.0, 30.0]`, `15.5`), `rain_wind_scale` (`[0.0, 6.0]`, `1.45`), `rain_width_m` (`[0.004, 0.06]`, `0.015`), `rain_length_m` (`[0.10, 1.50]`, `0.52`; validated `rain_length_m > rain_width_m * 2.0`), `rain_alpha` (`[0.05, 0.95]`, `0.36`), `rain_colour` (`Vec3` `[0.0, 1.5]`, `[0.76, 0.82, 0.90]`), `ripple_freq` (`[1.0, 12.0]`, `3.4`), `ripple_speed` (`[0.5, 8.0]`, `2.6`), `ripple_strength` (`[0.0, 0.25]`, `0.065`).
  - Snow: `snow_speed_mps` (`[0.3, 6.0]`, `1.65`), `snow_wind_scale` (`[0.0, 6.0]`, `1.25`), `snow_sway_m` (`[0.0, 3.0]`, `0.55`), `snow_sway_hz` (`[0.1, 3.0]`, `0.65`), `snow_calm_flutter` (`[0.0, 1.0]`, `0.25` — independent snow flutter in still air when `effective_wind_scale == 0`), `snow_size_m` (`[0.01, 0.15]`, `0.044`), `snow_alpha` (`[0.10, 1.0]`, `0.78`), `snow_colour` (`Vec3` `[0.0, 1.5]`, `[0.92, 0.95, 0.99]`).
  - Particle lighting: `ambient_weight` (`[0.0, 2.0]`, `0.72`), `sky_weight` (`[0.0, 2.0]`, `0.34`), `key_weight` (`[0.0, 2.0]`, `0.42`), `point_light_gain` (`[0.0, 3.0]`, `1.35`).
- **`lightning`** (strictly sky + omnidirectional ambient flash; no `key_boost` shadow/direction conflict, `B4`):
  - `interval_s` (`[2.0, 60.0]`, `6.5`), `first_strike_s` (`[0.0, 30.0]`, `1.8`), `double_gap_s` (`[0.05, 0.80]`, `0.15`), `rise_s` (`[0.005, 0.10]`, `0.02`), `decay_s` (`[0.04, 1.0]`, `0.18`), `second_weight` (`[0.0, 1.0]`, `0.62`), `tail_fade_s` (`[0.05, 1.0]`, `0.18`).
  - Cross-validated: `first_strike_s < interval_s` and `(double_gap_s + (decay_s * 3.0) + tail_fade_s) < interval_s` (guarantees flash decays strictly to `0.0` before `cycle` increments and `azimuth` steps, `I7`!).
  - `azimuth_deg` (`[-360.0, 360.0]`, `32.0`), `azimuth_step_deg` (`[-180.0, 180.0]`, `47.0`), `sky_az_power` (`[1.0, 24.0]`, `6.0`), `sky_elev_low` (`[0.0, 0.5]`, `0.02`), `sky_elev_high` (`[0.2, 1.0]`, `0.82`; validated `sky_elev_high > sky_elev_low + 0.15`), `sky_boost` (`[0.0, 4.0]`, `1.55`), `ambient_boost` (`[0.0, 2.0]`, `0.55`), `colour` (`Vec3` `[0.0, 2.0]`, `[0.78, 0.87, 1.0]`).
- **`snow`**:
  - `albedo` (`Vec3` `[0.4, 1.0]`, `[0.84, 0.88, 0.93]`), `roof_threshold_y` (`[0.10, 0.85]`, `0.26`), `foliage_threshold_y` (`[0.10, 0.85]`, `0.22`), `stone_threshold_y` (`[0.15, 0.90]`, `0.48`), `figure_threshold_y` (`[0.35, 0.92]`, `0.66`), `figure_max_weight` (`[0.0, 0.55]`, `0.26`), `slope_start` (`[0.02, 0.50]`, `0.16`), `slope_end` (`[0.08, 0.80]`, `0.40`; validated `slope_end > slope_start + 0.05`), `rut_clear` (`[0.0, 1.0]`, `0.78`), `sparkle_strength` (`[0.0, 1.0]`, `0.26`), `rain_darkening` (`[0.0, 0.45]`, `0.22`).

---

## 5. Clean 5-Stage `compose_frame` Evaluation Order (`B4`, `B5`, `I7`, `M1`)

Single continuous composition clock `atmo_time_s` (Round 1 already passes `atmo_time_s` into `compose_frame`; scenario-coupled `time_s` stays separate for wind/walk/cloth animation):

```
compose_frame(atmo, preset, overrides, atmo_time_s) -> FrameAtmosphere
```

1. **Resolve Season & Weather + Evaluate Stage 1/2 Base (`base`)**:
   - Look up `season` (`overrides.season` or `"summer"`) and `weather` (`overrides.weather` or `"clear"`).
   - Determine `season_neutral` and `weather_neutral` from effective field equality against identity (so explicit `--season summer --weather clear` is identical to unset).
   - Evaluate `sampled_tod_atmo` (scaling `solar.peak_elev_rad` by `season.solar_elev_scale`) if `tod_active`, else `baseline_atmo` (adjusting `sun_towards` elevation by `season.solar_elev_scale` clamped `>= shadow_min_elev_rad` only if `season.solar_elev_scale != 1.0`, leaving `summer` bit-exact!).
2. **Evaluate Raw Weather/Season Quantities & Raw Lightning (`I7`)**:
   - `raw_snow = clamp((season.snow_cover * (1.0 - weather.rain_snow_melt)) + weather.snow_cover_add, 0.0, 1.0)`.
   - `raw_lightning`: when `weather.lightning_enabled` and `atmo_time_s >= lightning.first_strike_s`:
     - `elapsed = atmo_time_s - lightning.first_strike_s`
     - `cycle = int(floor(elapsed / lightning.interval_s))`
     - `u = elapsed - (f32(cycle) * lightning.interval_s)`
     - `pulse(dt, dec) = if dt <= 0.0 then 0.0 else smoothstep_unit(0.0, lightning.rise_s, dt) * exp(-dt / dec)`
     - `tail = 1.0 - smoothstep_unit(lightning.interval_s - lightning.tail_fade_s, lightning.interval_s - 0.005, u)`
     - `raw_flash = clamp((pulse(u, lightning.decay_s) + (lightning.second_weight * pulse(u - lightning.double_gap_s, lightning.decay_s * 1.15))) * tail, 0.0, 1.0)`
     - `az = lightning.azimuth_rad + (f32(cycle) * lightning.azimuth_step_rad)` -> `l_dir = (sin(az), cos(az))`
     - Notice: strictly `0.0` for `t <= first_strike_s`, $C^0$ continuous at every strike and secondary pulse, and strictly `0.0` before `cycle` increments (so azimuth NEVER steps while visible!).
3. **Resolve ALL Explicit Stage 4 Overrides BEFORE Applying Downstream Colour Effects (`B4`)**:
   - `cloud_cover`: explicit `overrides.cloud_cover` wins; else if `weather_deck_active` (`cloud_cover_add != 0` or `cloud_cover_min > 0`), promote `< 0` via `atmo.sky.neutral_cloud_cover` then `clamp(max(c + add, min), 0, 1)`; else keep `base.cloud_cover` (`-1.0` preserved!).
   - `night_scale`: identical to Round 1 (`overrides.night_floor`).
   - `snow_cover` & `hill_snow_mix`:
     - If `let forced_snow = overrides.snow_cover`: `snow_cover = clamp(forced_snow, 0.0, 1.0)`, `hill_snow_mix = snow_cover * atmo.sky.hill_snow_scale` (so `--snow-cover 0` removes BOTH snow accumulation AND ridge frosting!).
     - Else: `snow_cover = raw_snow`, `hill_snow_mix = clamp(max(season.hill_snow_mix, snow_cover * atmo.sky.hill_snow_scale), 0.0, 1.0)`.
   - `precip_scale = overrides.precip_scale orelse 1.0`: `eff_precip = weather.precip_intensity * precip_scale`. When `eff_precip <= 0.001` or `weather.precip_kind == None`: `precip_count = 0`, `precip_rain = 0.0` (so `--precip-scale 0` cleanly disables airborne particles AND animated puddle ripples while preserving static puddles/wetness!). Otherwise `precip_count = clamp(int(round(min(eff_precip, 1.0) * f32(max_particles))), 1, max_particles)` and `precip_alpha_scale = clamp(sqrt(max(eff_precip, 0.01) / max(weather.precip_intensity, 0.01)), 0.0, 1.5)` (so `--precip-scale > 1.0` still visibly intensifies even `intensity == 1.0` storms!).
   - `lightning_scale = overrides.lightning_scale orelse 1.0`: `lightning_flash = clamp(raw_flash * lightning_scale, 0.0, 2.0)`.
4. **Apply Final Effective Season, Weather, Snow & Scaled Lightning ONCE**:
   - Ground palette: `ground_a/b/dirt = preset.ground_* * season.ground_*_mul` (exact identity in summer).
   - Wetness: `wetness = clamp(if weather.wetness_target >= 0.0 then weather.wetness_target else max(preset.wetness, season.wetness_floor), 0.0, 1.0)`.
   - Sky, ambient, key, shadow:
     - Single overcast equation: `overcast = if tod_active or cloud_overridden or weather_deck_active then smoothstep_unit(0.55, 1.0, max(cloud_cover, 0.0)) else 0.0`.
     - `key_atten = (1.0 - overcast * atmo.sky.overcast_key_atten) * weather.key_atten`.
     - `shadow_atten = (1.0 - overcast * atmo.sky.overcast_shadow_atten) * weather.shadow_atten`.
     - Apply `season.sky_tint * weather.sky_darken` to sky/clouds, `season.ambient_tint * weather.ambient_mul` to ambient, `season.sun_tint` to daytime key, `weather.fog_colour_tint` to fog.
     - Apply `hill_snow_mix` once to `hill_colour` (using snow albedo scaled by ambient luma so winter midnight hills stay dark silver-blue, not glowing white!).
     - Apply `lightning_flash` once: `sky_lightning = lightning_flash * atmo.lightning.sky_boost`, add `atmo.lightning.colour * (lightning_flash * atmo.lightning.ambient_boost)` to `ambient_above` (and `0.45x` to `ambient_below`). When `--lightning-scale 0`, `lightning_flash == 0.0`, producing bit-identical frames at strike and non-strike times!
   - Fog: bypass `fog_start_m`/`fog_end_m` adjustment when `weather.fog_range_mul == 1.0` (`B5`); otherwise `max(1.0, base * mul)` and `max(start + 10.0, base_end * mul)`. `fog_density = max(base.fog_density, weather.fog_density_min)`.
   - Stars: apply extra weather star suppression ONLY when `not weather_neutral` (`star_intensity * (1.0 - weather.sky_haze * 0.85) * (1.0 - smoothstep_unit(0.55, 0.95, max(cloud_cover, 0.0)) * 0.75)`), leaving Round 1 ToD+cloud star visibility 100% untouched!
5. **Stage 5 — Derived IBL Energy & Post Grade**:
   - `luma_active = tod_active or (not weather_neutral) or (not season_neutral) or (lightning_flash > 0.001)`.
   - Compute `env_ground_scale` and `sheen_energy` from final luminance ONLY when `luma_active`; otherwise strictly `1.0` (`B5` preserves Round 1 cloud-only compatibility!).
   - `env_cloud_amp = if cloud_cover < 0.0 then 1.0 else clamp(cloud_cover * 1.15, 0.08, 1.0)`.
   - Post grade multiplies `base.*_mul * weather.*_mul` and `season.saturation_mul`.

---

## 6. Shader & GL Contracts

### 6.1 Exact Piecewise Analytical Height-Fog Integral (`B3`)
For signed heights $h_0 = y_0 - y_{\text{base}}$, $h_1 = y_1 - y_{\text{base}}$ and $k = 1/H > 0$, integrating $\rho(h) = 1$ for $h \le 0$ and $e^{-kh}$ for $h > 0$:
```glsl
float height_fog_avg_density(float y0, float y1, float base_y, float inv_h) {
    float h0 = y0 - base_y;
    float h1 = y1 - base_y;
    if (h0 <= 0.0 && h1 <= 0.0) return 1.0;
    float lo = min(h0, h1);
    float hi = max(h0, h1);
    float span = hi - lo;
    if (lo >= 0.0) {
        float kd = inv_h * span;
        if (kd < 1e-3) return exp(-0.5 * inv_h * (lo + hi));
        return exp(-inv_h * lo) * (1.0 - exp(-kd)) / kd;
    }
    // Ray crosses h = 0 (lo < 0 < hi): exact submerged segment + cancellation-free above-base segment
    if (span <= 1e-12) return 1.0;
    float kh = inv_h * hi;
    float above_int = (kh < 1e-3)
        ? (hi * (1.0 - 0.5 * kh + (kh * kh) * (1.0 / 6.0)))
        : ((1.0 - exp(-kh)) / inv_h);
    return clamp((-lo + above_int) / span, 0.0, 1.0);
}
```
- Verified exact for both-below (`1.0`), both-above (cancellation-free `exp(-k*lo)*(1-exp(-kd))/kd`), crossing in either direction (`(-10, +10, H=10)` -> `0.81606`), tiny near-horizontal crossings (`(-1e-6, +1e-6)` -> `~1.0`), horizontal/near-horizontal (`kd < 1e-3`), and extreme elevations (`h = 500 m`).
- When `height_fog.x <= 0.001`, skipped completely so Round 1 (and baseline linear) haze runs verbatim.
- Mirrored in `client/atmosphere.pmr` and unit-tested across all 7 cases in `client/atmosphere_test.pmr`.

### 6.2 Exhaustive Surface Snow Classification & Wet/Snow Precedence (`I8`)
Every surface `0u..30u` belongs to exactly one snow class:
- **Excluded (`0.0`)**: `0 Face`, `15 Skin`, `17 Marker`, `18 Standard`, `24 Window`, `25 Ember`, `26 Flame`, `27 Lantern`, `28 Opening`, `29 WindowHearth`.
- **Roofs (`roof_threshold_y`, world-space drift noise)**: `21 Thatch`, `22 Shingle`.
- **Foliage (`foliage_threshold_y`, world-space bough drift)**: `30 Evergreen` (full pillow weight), `9 Foliage` (moderate weight on winter twigs).
- **Static Stone/Walls/Timber (`stone_threshold_y`, world-space noise)**: `10 Stone`, `19 Plaster` (horizontal ledges/tops only), `20 Timber`, `23 Masonry`.
- **Figures & Carried Equipment (`figure_threshold_y`, capped at `figure_max_weight`, local/seed-locked noise so snow never swims on moving units!)**: `1 Tabard`, `2 Cloth`, `3 Leather`, `4 Metal`, `5 Wood`, `6 Shield`, `7 Horse`, `8 Banner`, `11 Mail`, `12 Linen`, `13 Burlap`, `14 Straw`, `16 Hair`.

**Precedence & Performance Gate**:
1. Existing `wetness` roughness runs unchanged when `rain_soak == 0` and `snow_cover == 0`.
2. `rain_soak` porous darkening (`1.0 - rain_darkening * rain_soak * soak_factor`, metals/faces/emissives excluded) and upward wet sheen are gated by `(rain_soak > 0.001)` and attenuated by `(1.0 - snow_w)`.
3. Snow accumulation noise is strictly gated behind `(snow_cover > 0.001) && !snow_excluded && (n_geom.y > surf_thresh - 0.14)` (~70% of fragments skip snow noise completely!), and blends `col -> snow_albedo`, `metalness -> 0.0`, `roughness -> 0.72`, `cloth_sheen -> 0.0` LAST before lighting so wet sheen never bleeds through opaque snow and snow receives full ambient, directional, shadow, and bounded local point lighting before ACES.

### 6.3 Unified Wind Coupling (`I1`)
- `Renderer` stores base wind values from `idle::Idle` (`speed_x`, `speed_z`, `spatial_freq * TAU`, `churn_hz`, `base_scale`, `foliage_sway_m`, `foliage_rustle_m`, `sharp_mix`, `banner_flutter`, `standard_flutter`, `dir_x`, `dir_z`).
- Every frame computes `effective_wind_scale = clamp(base_scale * frame_atmo.wind_mul, 0.0, atmo.precipitation.max_effective_wind_scale)` once on CPU and uploads scaled `env_gust` / `env_cloth` to `shadow_program` and `block_program` AND `(speed_x * effective_wind_scale, speed_z * effective_wind_scale, effective_wind_scale)` to `precip_program`.
- When `--wind-scale 0` (`base_scale == 0.0`), `effective_wind_scale == 0.0` unconditionally: foliage sway/rustle, cloth flutter, and wind-driven flame lean drop to zero (preserving Round 1's independent thermal flame rise/flicker), rain falls strictly vertically, and snow retains gentle `snow_calm_flutter` terminal drift.

### 6.4 GPU-Procedural 3D Precipitation Pass (`PRECIP_VERT` / `PRECIP_FRAG`, `I2–I5`, `I9`)
- **Zero VBO / zero CPU particle loop**: single `gl::draw_arrays_instanced(gl::TRIANGLES, 0, 6, precip_count)` on `r.empty_vao` inside Pass 2d (skipped when `precip_count == 0`).
- **Two Overlapping Camera-Anchored World-Locked Boxes**:
  - `near_count = clamp(int(round(f32(total) * near_fraction)), 0, total)`; `id < near_count` uses near box (`34 × 18 × 34 m`), `id >= near_count` uses far box (`72 × 28 × 72 m`).
  - Constant mean velocity `vel = vec3(wind_x * wind_scale, -fall_speed, wind_z * wind_scale)` multiplied by `atmo_time_s` inside `fract((seed * box_size + vel * atmo_time_s - box_min) / box_size)` (plus bounded periodic sinusoidal lateral flutter for snow) -> strictly discontinuity-free for any `atmo_time_s` and any camera motion (`I3`).
  - Smooth fade across all 3 box faces (`edge_fade_frac`) + near-lens fade (`near_fade_m`).
- **Non-Degenerate Billboarding (`I2`)**:
  - `PRECIP_VERT` receives **normalized unit** `cam_right_unit` and `cam_up_unit` (extracted from `camera.right`/`camera.up_axis` via `normalize` on CPU) plus `eye`.
  - Guard `to_cam_len < 1e-4` -> `v_alpha = 0.0`.
  - Rain projects `fall_dir = normalize(vel)` onto the plane perpendicular to `to_cam`: `proj = fall_dir - to_cam * dot(fall_dir, to_cam)`, `plen = length(proj)`. If `plen > 1e-3`, `streak_up = proj / plen`, `streak_right = normalize(cross(to_cam, streak_up))`, `eff_len = mix(width * 1.4, length, plen)`; else fallback `streak_up = cam_up_unit`, `streak_right = cam_right_unit`, `eff_len = width * 1.4` (clean small end-on droplet, zero degenerate triangle!).
  - Snow uses `cam_right_unit` / `cam_up_unit` with gentle per-flake rotation.
- **Bounded Point-Light Illumination (`I9`)**:
  - `PRECIP_VERT` loops over `min(point_light_count, max_precip_lights)` (default top `8` highest-scoring lights from `LightSelector`) using `point_light_pos[0]` / `point_light_col[0]`, illuminating rain streaks and snowflakes passing near campfires/braziers/torches at low vertex cost.
- **Strict GL State Isolation (`I4`, `I5`)**:
  - `PRECIP_FRAG` writes `layout(location = 0) out vec4 out_colour;` only.
  - Before draw (while `r.drawn.framebuffer` is bound): `gl::draw_buffer(gl::COLOR_ATTACHMENT0)`, `gl::enable(gl::DEPTH_TEST)`, `gl::depth_mask(0)`, `gl::disable(gl::CULL_FACE)`, `gl::enable(gl::BLEND)`, `gl::blend_func_separate(gl::SRC_ALPHA, gl::ONE_MINUS_SRC_ALPHA, gl::ZERO, gl::ONE)` (`gl::ZERO` verified present in `vendor/gl.pmr:77`).
  - Immediately after draw (before `r.resolve()`): restore `gl::draw_buffers(2, &[COLOR_ATTACHMENT0, COLOR_ATTACHMENT1])`, `gl::blend_func_separate(gl::SRC_ALPHA, gl::ONE_MINUS_SRC_ALPHA, gl::ONE, gl::ONE_MINUS_SRC_ALPHA)`, `gl::disable(gl::BLEND)`, `gl::enable(gl::CULL_FACE)`, `gl::depth_mask(1)`, `gl::bind_vertex_array(0)`, and `gl::use_program(0)` (pass-boundary contract).
  - **Marker Policy (`I4`)**: 3D depth-tested rain/snow intentionally passes in front of ground tactical markers while preserving `out_colour.a` (`dst.a` untouched) and `out_gbuf` (`COLOR_ATTACHMENT1` untouched); `PRECIP_VERT` strictly enforces content-driven opacity ceilings (`rain_max_alpha = 0.44` for thin streaks, `snow_max_alpha = 0.85` for feathered small snowflakes) even at maximum `--precip-scale 2.5`, keeping markers clearly readable and `ink_banner` outlines completely artifact-free (verified by capture on `render_gate`).
  - Shader compile/link/uniform failure cleanup deletes all previously created programs cleanly without leaks.

---

## 7. CLI Overrides & Study Scenarios

- **CLI Flags (`client/main.pmr`)**: `--season <spring|summer|autumn|winter>`, `--weather <clear|mist|light_rain|heavy_rain|light_snow|heavy_snow|storm>`, `--snow-cover <0..1|-1>`, `--precip-scale <0..2.5|-1>`, `--lightning-scale <0..2|-1>` — all checking finiteness before narrowing and exact `-1.0` unset sentinel (`BadSeason`, `BadWeather`, `BadSnowCover`, `BadPrecipScale`, `BadLightningScale`).
- **Study Scenarios**:
  - New `weather_study` + `cameras/weather_study.json` (locked 12 s camera, `sway_m: 0.0`, `relief_scale: 1.0`, foreground cart-road wheel ruts + West/East soldiers, warhorse, banner standard + thatch cottage, slate hall, stone wall, campfire/brazier/lantern + oak, birch, pine, bush, boulder against rising hillside).
  - Reuse `tod_hamlet` (hamlet square + night lights), `terrain_showcase` (moving-camera valley panorama testing world-locked wrapping, near-lens stability, and height-fog crossing rays), `render_bench`, `gfx_bench_5k`, and `gfx_bench_5k_night`.
