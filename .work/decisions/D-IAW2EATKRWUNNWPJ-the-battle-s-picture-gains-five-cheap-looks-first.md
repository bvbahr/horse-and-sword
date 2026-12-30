---
status: accepted
date: 2026-12-30
read_if:
  - you change how the battle's ground, sky, light, trees, shadows or grass look
  - you propose ambient occlusion or another costly pass for the battle
refs:
  - client/shaders.pmr
  - content/render/styles/gritty_lowfi.json
---

# D-IAW2EATKRWUNNWPJ The battle's picture gains five cheap looks first, then shadows, then grass, and no ambient shading

## Context
Nine single looks were tried on the battle's picture in gritty_lowfi (U-PMO5ZUSRPEV57FQX), each measured on the graphics card and shown before and after. The weakest machine meant is a laptop with Intel Iris Xe, which could only be estimated.

## Decision
The owner agreed on 2026-12-30: first noise without a grid, a horizon in haze, readable shade, calmer trees and ground with relief; then shadows without streaks that reach further; then blades of grass. Ambient shading is left out.

## Why
The five together cost 0.14 ms for 5,000 soldiers and suit weak cards too, so they go to everybody at once. Shadows cost 0.5 ms, as the casters are drawn twice, and grass, which the eye gains most from, shimmers under a slow camera and hides blood that lies, so both need work of their own. All nine at once would likely miss 60 frames a second on Iris Xe. Ambient shading cost as much as the five and changed nothing that the eye could find.

## Consequences
Shadows and grass have to be something that a weak machine can do without. The glow of flames at dusk is not decided. Mending the noise moves the green and brown areas of the ground.
