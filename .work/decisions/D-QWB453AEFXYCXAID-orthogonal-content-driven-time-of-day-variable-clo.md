---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you are tuning or extending Time of Day lighting, sky/clouds, night readability, dusk hearth windows, or dynamic local point lights
  - you are adding seasons, weather, or precipitation on top of FrameAtmosphere
refs:
  - content/render/atmosphere.json
  - client/atmosphere.pmr
  - client/pose.pmr
  - client/shaders.pmr
  - client/render.pmr
  - content/render/bodies.json
---

# D-QWB453AEFXYCXAID Orthogonal content-driven Time of Day, variable cloud cover, and bounded local point lights

## Context
D-V7NZ7OSX5GAO4YUZ kept gritty_lowfi clear dry midday as the baseline and deferred atmospheric mood to an orthogonal layer. Task U-MK35SS64PNAR3KXF explored Round 1 of Weather & Time of Day (visual notebook): six named time beats plus continuous 24h playback, variable cloud cover, moon and stars, automatic dusk and night hearth windows, and a bounded dynamic local point-light spike covering immobile props and carried torch-bearers, evaluated on dert review sheet weather-tod-r1/weather-tod-r1.ask.json with stills, 30 fps clips, and 3-repeat interleaved 5,000-agent benchmarks on gpc21.

## Decision
Keep Time of Day orthogonal to art styles in content/render/atmosphere.json and client/atmosphere.pmr via the five-stage FrameAtmosphere composition pipeline while preserving default clear dry gritty_lowfi midday when --tod is unset. Ship the six approved time beats (dawn, midday, afternoon, evening, dusk, midnight) with cyclic 24h interpolation, variable cloud cover attenuation, midnight readability at night_floor 1.0, automatic staggered dusk/night warmth on leaded hearth windows using LOD- and motion-invariant per-pane seeds, and bounded dynamic local point lights (cap 24 active with temporal hysteresis and deterministic tie-breaking) driven by sparse Carried.emitters across immobile props (campfire_hearth, iron_brazier, lantern_post) and carried units (torchbearer, rider_torchbearer, horse_torchbearer). Leave the stage-3 WeatherState seam ready for Round 2 seasons and weather/precipitation.

## Why
Separating celestial sun/moon arcs, twilight handoff, and overcast cloud response from style presets lets every style inherit time-of-day mood without polluting clear dry midday readability (D-V7NZ7OSX5GAO4YUZ, D-IXVTAKKSGLMVXCRF). Keeping night_floor at 1.0 preserves silhouettes and West crimson/gold vs East blue/steel faction recognition across 5,000-agent midnight formations without turning midnight into daytime, while warm dusk hearth windows and flickering point lights anchor nocturnal settlements and marching torches. Collecting emitters and hearth window tags sparsely outside the hot rigid-part pose loop preserves the 60-byte pose::Instance layout and holds 24 active lights to +0.17 ms GPU p50 (+0.43 ms p99) on 5,000-agent gfx_bench_5k_night (304 / 161 fps tiered, 178 / 100 fps full detail).

## Consequences
All beat palettes, celestial arcs, cloud attenuation, window hearth warmth, and emitter profiles remain content-driven in content/render/atmosphere.json and content/render/bodies.json. Round 2 seasons and weather/precipitation build directly onto FrameAtmosphere stage 3 and the wet-ground material hooks without altering the 60-byte instance contract or midday defaults.
