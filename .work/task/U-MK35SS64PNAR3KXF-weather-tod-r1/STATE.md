---
phase: initialize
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
- `content/render/atmosphere.json` + `client/atmosphere.pmr` + `client/atmosphere_test.pmr`: orthogonal 24h Time-of-Day presets & cyclic interpolation, solar/lunar arcs, twilight shadow handoff, and CPU point-light selection/flicker.
- `client/bodies.pmr`, `content/render/bodies.json`, `client/pose.pmr`, `client/pose_test.pmr`: optional `"light"` emitter profile on blocks, immobile light props (`campfire_hearth` updated, `iron_brazier`, `lantern_post`), carried light units (`torchbearer`, `rider_torchbearer` + `horse_torchbearer`), and zero-overhead outlined light collection.
- `client/shaders.pmr`, `client/render.pmr`, `client/stage.pmr`, `client/main.pmr`: dynamic atmosphere uniforms, variable cloud cover, sun/moon/starfield, dusk/night `Surface.Window` hearth warmth, upright `Surface.Ember` flames, bounded 24-light PBR/ground loops, and CLI overrides (`--tod`, `--tod-cycle`, `--cloud-cover`, `--lights-scale`, `--night-floor`).
- Study scenarios (`tod_hamlet`, `tod_lights_closeup`), 5k `gpc21` benchmarks, and dert review sheet (`weather-tod-r1.ask.json`).

Out:
- Round 2 Seasons (Spring/Summer/Autumn/Winter) and Weather/Precipitation (Mist, Light/Heavy Rain, Snow, distant storm lightning) — deferred to follow-up task after Round 1 owner review.
- Interior lighting / per-room occlusion / point-light shadow cubemaps.
- Edits to melee combat poses (`content/render/poses.json`), fight rules, or existing fighter weapon rigs (avoiding active `s-chop-thrust` sibling work).

## Context & constraints
- Branched from `main` at `2315e46` in isolated worktree `/scratch/agent2/horse-and-sword/weather-tod-r1`.
- Cornerstones & decisions: `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms), `D-V7NZ7OSX5GAO4YUZ` (atmosphere orthogonal to styles; clear dry midday default), `D-ZH3RZGOSY5JDPI3L` (`gritty_lowfi` locked direction).
- Performance learnings: `L-2ZNWEEULIXXER4L7` (5k GPU budget on `gpc21`), `L-Q6YLI5KWYQJF77DR` (keep `pose()` stack compact and plain-part hot loop untouched; precompute shader frame-invariants on CPU).
- Mandatory reviewer: `agent-herder` with `openai-codex/gpt-6.3-astra` at `medium` thinking effort for BOTH plan+design AND implementation.

## Next
Run `dp check`, commit the initial design/plan draft, then launch `6.3-astra medium` via `agent-herder` for the Plan+Design review.

## Evidence
- Initialized `task/weather-tod-r1` (`U-MK35SS64PNAR3KXF`) with `DESIGN.md` and `PLAN.md` in worktree `/scratch/agent2/horse-and-sword/weather-tod-r1`.

## Harvest
- [ ] backlog: Round 2 Weather & Seasons (Spring, Summer, Autumn, Winter; Clear, Mist, Light/Heavy Rain, Light/Heavy Snow + distant storm lightning) building on Round 1's orthogonal `FrameAtmosphere` layer.
