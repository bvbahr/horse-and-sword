---
date: 2026-12-30
read_if:
  - you distinguish early-stopped blow rebounds from exact combat landings in client/glide.pmr or client/poses.pmr
refs:
  - client/poses.pmr#stopped_s
  - client/glide.pmr#step
---

# L-MPZPNUKGC24QEBN7 fight_poses::stopped_s returns some(0.0) on exact Stop(at=1.0) landing frames

## Observation
`fight_poses::stopped_s(poses, fight)` returns `some(0.0)` on an exact landing frame where `wound == stop.at` and `struck_s == 0.0` (such as `Stop(at = 1.0)`). Treating any `some(_)` return as an early-stopped rebound misclassifies exact `Stop(at = 1.0)` landings and leaves spurious residual glide offset on the landing frame.

## Why it matters
Callers separating early-stopped rebounds from exact combat landings must check `since_s > 0.0`, keeping exact `wound == 1.0` landings free of glide residual while letting early-stopped rebounds glide smoothly with the arms. This stops applying only if `stopped_s` is changed to return `none` when `since_s == 0.0`.
