---
status: accepted
date: 2026-12-27
read_if:
  - you change how corpses fall, how posing keeps per-agent state, or the memory cost of fallen soldiers
refs:
  - client/pose.pmr#stand_again
  - client/pose.pmr#Track
---

# D-Q5PD33QU5E6QN6YP The fallen are posed again from their frozen track rather than keeping a pose per corpse

## Context
A soldier killed mid-blow or behind a raised shield previously jumped in one frame to standing at ease before falling, which will look even worse once the whole chest turns with blows.

## Decision
For the short fade at the start of a fall (`fade_s`), the fallen soldier is posed again from his frozen `Track` (`glide` and `posed_mps`) and blended into the fall, rather than storing a snapshot pose per corpse.

## Why
A battle accumulates thousands of corpses, so per-corpse pose memory would grow with the dead. At most a few dozen men are fading into their fall at once in the densest scene, so re-posing only those few from their already-frozen `Track` costs ~0.17 ms median and adds no per-corpse storage.

## Consequences
- Only soldiers who were posed in their nearest form before dying have `posed_mps` and fade from their last pose; far soldiers fall directly as before.
- `stand_again` reuses `pose_standing` without mutating `Track.held`.
