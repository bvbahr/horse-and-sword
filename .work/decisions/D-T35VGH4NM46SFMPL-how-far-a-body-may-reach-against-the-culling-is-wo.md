---
status: accepted
date: 2026-12-24
read_if:
  - you add a motion to a body, by a pose, the idling, a shader or a fall
  - bodies vanish at the edge of the view
refs:
  - client/pose.pmr#reach_of
  - client/pose.pmr#stirred_most
  - client/idle.pmr#shift_most
  - core/shapes/poses.pmr#shift_most
---

# D-T35VGH4NM46SFMPL How far a body may reach against the culling is worked out from the content, and refuses none

## Context
A body whose reach lies out of view is not posed. The reach was the body's shape plus a fixed 3 m for all that moves it, and no content was held to those 3 m: a mod could make bodies vanish at the edge of the view, with nothing said as it loaded.

## Decision
The reach is worked out from the content as it loads: the furthest that the poses, the idling, a mount, the wind and a fall can take any block, by an upper bound for each. No content is refused for moving far.

## Why
Refusing what goes past a fixed room needs the same bound, so it is no simpler, and it takes freedom from a mod to spare us nothing. Narrower ranges in the loaders would have to shrink about tenfold to fit 3 m. Posing every kind at load and taking the furthest gives what was seen, not what can happen: a sweep that came near took minutes.

An upper bound is worth its length because its failure is silent: too large costs a mod some frame time, too small makes a soldier disappear.

## Consequences
The bounds of the idle motions and of the shaders' waves are numbers copied from the code that makes the motion; whoever raises one there must raise it here. Content at the limits of its ranges reaches two to three times as far as it is ever drawn, so it is hardly culled.
