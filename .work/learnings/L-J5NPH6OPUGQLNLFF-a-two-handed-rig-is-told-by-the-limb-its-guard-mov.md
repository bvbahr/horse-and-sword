---
date: 2026-12-30
read_if:
  - you pose or bend a body that may hold its weapon in both hands
refs:
  - client/pose.pmr#is_two_handed_rig
  - dev/fit_arms/spec.pmr#is_two_handed_parry_rig
---

# L-J5NPH6OPUGQLNLFF A two-handed rig is told by the limb its guard moves, not by whether the off arm moves

## Observation
Whether a rig holds its weapon in both hands was first read from whether the off arm moves in its blows. That called one-handed rigs two-handed, since they balance with the free arm. What tells is the guard: the limb it moves carries the weapon arm and the off arm both. A two-handed recoil goes on that common limb and on neither arm, and then the grip holds to 0.0004 mm.

## Why it matters
Turning one arm of a two-handed grip tears the hand off the haft. `dev/fit_arms` asks the same question of the same rigs, so the two must keep agreeing.
