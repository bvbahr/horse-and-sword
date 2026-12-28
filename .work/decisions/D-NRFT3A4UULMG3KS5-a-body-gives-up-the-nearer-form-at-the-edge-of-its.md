---
status: accepted
date: 2026-12-26
read_if:
  - you change when a body changes its form by distance, or what is kept of a soldier from frame to frame
  - you set the distances of the forms or the hold in content/render/render.json
refs:
  - client/pose.pmr#drawn_tier
  - client/pose.pmr#Track
  - client/look.pmr#tier_hold_m
---

# D-NRFT3A4UULMG3KS5 A body gives up the nearer form at the edge of its distance and takes it again only further in

## Context
A soldier about 75 or 200 m away changed between two forms of his body with every small move of his or of the camera, and his company's cloth, twice as large in one of them, showed it across the field.

## Decision
A body gives up the nearer form at the edge of its distance and takes it again only `tier_hold_m` further in. What it was last drawn in belongs to the soldier and not to his place among the views; one who was not drawn, who fell or whose battle began anew starts from his distance alone.

## Why
A band has to widen one of the two forms. Widening the farther one keeps the number of costly bodies at or below what the distances were chosen for, so the band costs no frame time whoever moves; widening the nearer one would put the most bodies in it just when the camera pulls back over a full field. Views close up when some are missing, so a form kept by place would pass from one man to the next.

## Consequences
- Coming closer, a body turns to its fuller form a few metres later than the distance says.
- A man who falls inside the band changes once more, from the far form he was held in to the near one he is laid in.
