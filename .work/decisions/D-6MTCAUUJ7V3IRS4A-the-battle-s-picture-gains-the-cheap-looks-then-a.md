---
status: accepted
date: 2026-12-31
read_if:
  - you change how the battle's ground, sky, light, trees, shadows, grass or flames look, or how a frame is drawn
  - you propose ambient occlusion or another costly pass for the battle
refs:
  - client/shaders.pmr
  - client/render.pmr
supersedes:
  - D-IAW2EATKRWUNNWPJ
---

# D-6MTCAUUJ7V3IRS4A The battle's picture gains the cheap looks, then a cheaper frame, then shadows, grass and a glow, and no ambient shading

## Context
Nine single looks were tried on the battle's picture in gritty_lowfi, and five ways to make a frame faster, each measured (U-PMO5ZUSRPEV57FQX; the trials' code lies as patches on the shelf, graphics/gfx-look.patch and graphics-cost/gfx-cost.patch). The frame limits are met without any of them. The weakest machine meant is a laptop with Intel Iris Xe, which could only be estimated.

## Decision
The owner chose on 2026-12-30, on two sheets. First the five cheap looks: noise without a grid, a horizon in haze, readable shade, calmer trees and ground with relief. Then all five speed changes: bodies posed on several threads, the nearest men first, blocks from a buffer texture with three faces each, no outline target for a style without ink, and the sky last. Then shadows without streaks that reach further, then blades of grass. Flames, torches and lit windows get a soft glow. Ambient shading is left out.

## Why
The cheap looks cost next to nothing and suit weak cards, so everybody gets them at once. The speed changes about halve a crowded frame on every card measured, and make the room on a weak laptop that the shadows need: they draw each soldier once more, which a block from the buffer texture makes 3 to 5 times cheaper. Grass, which the eye gains most from, shimmers under a slow camera and hides blood that lies, so it needs work of its own. Ambient shading cost as much as the cheap looks and changed nothing that the eye could find.

## Consequences
Grass need not wait for the speed changes. Shadows, grass and the glow have to be something that a weak machine can do without.
