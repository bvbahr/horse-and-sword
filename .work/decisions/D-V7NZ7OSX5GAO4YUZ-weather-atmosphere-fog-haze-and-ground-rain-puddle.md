---
status: accepted
date: 2026-12-20
read_if:
  - you are tuning fog, atmospheric haze, weather presets, ground wetness, or rain puddles in styles or shaders
refs:
  - content/render/styles/gritty_lowfi.json
  - content/render/styles/gritty_sunbreak.json
  - content/render/styles/gritty_dark_iron.json
  - client/shaders.pmr
---

# D-V7NZ7OSX5GAO4YUZ Weather atmosphere (fog/haze and ground rain puddles) is orthogonal to visual styles

## Context
Owner reviews on haze-ab and terrain-and-foliage flagged two environmental effects that read wrong when permanently baked into the default clear-sky style: heavy mid-range mist (36 to 220 m) and standing rainwater pools on dry cart roads.

## Decision
Treat atmospheric haze/fog and standing rainwater puddles as orthogonal weather conditions rather than permanent traits of a visual style:
- Default clear-sky presets (gritty_lowfi, gritty_sunbreak) use horizon-only fog (240 to 1300 m) and dry or lightly damp ground (wetness <= 0.25) with zero standing rainwater puddles.
- Standing road rainwater pools are gated in GROUND_FRAG on recent rain (wetness > 0.50), appearing alongside deliberate storm mist (60 to 340 m) on wet weather presets such as gritty_dark_iron (wetness 0.95).
- Visual styles should define plausible per-preset weather/haze ranges when dynamic weather is wired in, rather than locking one mist or rain state onto every battle.

## Why
Permanent close-range mist dulled tactical silhouettes and obscured the rolling hills, while standing rainwater pools looked out of place under dry overcast or sunlit skies. Separating weather from style keeps tactical clarity high by default while preserving dramatic storm atmosphere when it has rained.

## Consequences
Future battle weather systems drive fog_range and wetness orthogonally from the active visual style preset.
