---
date: 2026-12-31
read_if:
  - you change how the host places a player who strikes
  - you explain why a blow judged late differs from the player's screen
refs:
  - core/net/fight.pmr#struck_from
---

# L-XPGNU5X5V53RGQ3V On foot the host believes a player's place tick by tick, so a late blow can start from the host's place and go on from the player's

## Observation
`struck_from` holds the place a player on foot gives with their blow against where the host had them, and does so anew for every tick of the strike. At a high delay the host had them farther than `melee.trust_m` away in the first ticks and near enough in the later ones. One blow is then judged from two places: the host's first, the player's after. A rider's place is instead carried forward from the release, once.

## Why it matters
It looks like a fault of the rewind when a staged late blow differs from the same blow judged in time, and is not: 11 of 5,184 staged blows differ at 100 ms and 100 at 200 ms, none to the player's harm. A test that compares the two has to keep the player within the trust at every tick of the strike.
