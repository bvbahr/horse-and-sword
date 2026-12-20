---
status: accepted
date: 2026-12-20
read_if:
  - changing how orders are aimed, the camera's mouse capture, or the point key
refs:
  - client/controls.pmr
  - content/render/controls.json
  - content/render/crosshair.json
---

# D-4K6OTUXIADVHFZEC While the mouse looks, orders go to the ground under the crosshair, and a held key frees the cursor to point

## Context
Free look captures the mouse, so the cursor that orders used to point with is gone while the player looks.

## Decision
One aiming rule in first and third person: the order goes where the view's centre meets the ground; holding the point key frees the cursor to pick ground off-centre, starting at the crosshair.

## Why
Players aim melee and orders with the same look, so the centre is where their attention already is; a held key keeps the off-centre pick without a mode the player must remember to leave.

## Consequences
The point key is content, so a player rebinds it. It was Left Alt, which competes with window managers' Alt-drag and, held with F4 (the take-soldier key), closes the window on most desktops, so it is F3 (owner, drive-calls/2026-12-20p-free-camera).
