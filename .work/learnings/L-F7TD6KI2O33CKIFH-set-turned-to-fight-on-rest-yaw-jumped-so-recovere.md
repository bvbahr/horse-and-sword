---
date: 2026-12-30
read_if:
  - changing turned construction or yaw_jumped transitions in client/glide.pmr
refs:
  - client/glide.pmr#step
---

# L-F7TD6KI2O33CKIFH Set turned to fight on rest yaw_jumped so recovered stopped blows never synthesize mid-strike poses

## Observation
Inheriting was.blow and was.wound with fight.stop when transitioning from a recovered stopped blow (wound < 1.0, stopped recovered) to AT_REST synthesizes an unstopped mid-strike pose.

## Why it matters
Using fight directly when yaw_jumped fires at rest keeps rest-yaw glides anchored on the rest pose without injecting phantom mid-strike arm offsets.
