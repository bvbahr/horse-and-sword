---
status: accepted
date: 2027-01-01
read_if:
  - you add something that lies on the ground, or stands on it without being a block
  - you change the order of the scene's passes, its depth buffer or the stencil
refs:
  - client/blood_pass.pmr#draw_lying
  - client/render.pmr#draw
---

# D-A3B6GD5HARGYIV66 What lies on the ground and costs much to shade is drawn after the blocks, where none covers it

## Context
The blood on the ground was blended over it before the men were drawn, so that they stood on it. Among the dead it took up to 41 ms of a weak card's frame, and nearly all of that was spent on blood which the men then hid.

## Decision
What lies on the ground and is costly to shade is drawn after the blocks. They mark the stencil, and it is drawn where they left no mark.

## Why
- The cost was in what is hidden, not in how it is shaded: on two weak cards this brings the worst second from some 40 ms under 3, and no cheaper way of shading came below 4.
- Depth alone does not do. The blood is drawn a little nearer than it lies, so that it does not flicker with the ground, and would paint over soles and the dead.

## Consequences
The scene's depth buffer has a stencil, which only this uses. Whatever else comes to stand on the ground without being a block has to mark it too, or the blood will lie over it. Blood in the open costs as much as it did.
