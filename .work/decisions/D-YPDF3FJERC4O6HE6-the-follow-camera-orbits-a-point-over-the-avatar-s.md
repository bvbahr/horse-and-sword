---
status: accepted
date: 2026-12-20
read_if:
  - changing the follow camera, its zoom, or what pitch melee aims by
refs:
  - client/follow.pmr
  - content/render/cameras/follow_avatar.json
---

# D-YPDF3FJERC4O6HE6 The follow camera orbits a point over the avatar's shoulder, and rises and tips down only late in its zoom

## Context
The same camera serves fighting close and ordering formations from far, and melee aims by the player's look.

## Decision
The view turns about a point over the shoulder at the player's pitch plus a zoom tilt; the point's rise and the tilt grow with the square of the zoom's distance share; melee aims by the player's pitch without the tilt.

## Why
A linear blend lifted the close views and pushed the crosshair metres ahead of the avatar, which spoils aiming a blow; late rise keeps the fight views over the shoulder while the far end still looks down on the formations. Keeping the tilt out of the melee gaze means zooming never changes where a blow is aimed.

## Consequences
The player's pitch is clamped per zoom so the view's clamp never swallows mouse motion.
