---
date: 2026-12-20
read_if:
  - you change how the host rewinds or judges blows
  - a bench keeps its avatars still
refs:
  - core/net/rewind.pmr
---

# L-7PALH2VCF7LX63TW Judging a blow by the attacker's present position disagrees with the attacker's screen once avatars move

## Observation
With the target rewound to the player's view tick but the attacker taken where the host has it, about 6 % of own blows that looked like misses on the attacker's screen were judged hits (and 0.6 % the reverse), because the client predicts its own avatar a few ticks ahead of the host. A bench with standing avatars showed none of it.

## Why it matters
Melee benches must move their avatars, and lag compensation has to place the attacker as well as the target.
