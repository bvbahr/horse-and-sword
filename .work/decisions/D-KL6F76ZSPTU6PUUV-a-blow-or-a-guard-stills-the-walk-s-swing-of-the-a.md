---
status: accepted
date: 2026-12-22
read_if:
  - you write or change a blow, a guard or a rig in poses.json
  - you change how a walking body's arms swing
refs:
  - client/poses.pmr#swing_left
  - content/render/poses.json
---

# D-KL6F76ZSPTU6PUUV A blow or a guard stills the walk's swing of the arms it moves and of no other

## Context
Since the arms bend (slice s-elbows), a walking soldier's hand and grip came apart when the walk's swing ran on through a blow or a guard.

## Decision
A guard cuts the swing of the whole arm it moves. A blow fades its arm's swing as it is raised and gives it back as it recovers. The other arm walks on, and what a hand holds swings with its arm about the shoulder.

## Why
With a bent arm the old swing pulled hand and grip apart. Stilling both arms made a walking swordsman's point jump 20 cm at every guard.

## Consequences
The shield arm still snaps when a guard changes, and a rig that hangs both arms on one trunk limb counts them as one arm (B-4IFO4I2FYWNAX6N3).
