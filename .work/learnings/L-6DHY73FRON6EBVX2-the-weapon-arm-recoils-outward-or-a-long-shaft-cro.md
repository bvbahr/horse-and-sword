---
date: 2026-12-30
read_if:
  - you tune the angles of the reactions, or add one that moves the weapon arm
refs:
  - content/render/reactions.json
  - client/reactions.pmr#evaluate
---

# L-6DHY73FRON6EBVX2 The weapon arm recoils outward, or a long shaft crosses the first-person eye

## Observation
The sword shipped swinging inward when its blow was stopped, and a long shaft then crossed the first-person eye. In a body's frame +x is to its left and +z ahead, so the right arm's weapon goes outward with a negative yaw. Outward, the nearest weapon block stays 95.7 mm from the eye, where anything nearer than 73.3 mm is hidden and flickers.

## Why it matters
A recoil that looks right from outside can hide the weapon for a frame or two in first person, and only the clearance test tells. Tuning the angles in `reactions.json` can bring it back.
