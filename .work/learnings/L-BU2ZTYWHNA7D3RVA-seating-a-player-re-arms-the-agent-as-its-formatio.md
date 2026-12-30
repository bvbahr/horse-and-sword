---
date: 2026-12-30
read_if:
  - you write a test with a player on a horse or with arms other than the formation's
refs:
  - core/battle/world.pmr#add_player
---

# L-BU2ZTYWHNA7D3RVA Seating a player re-arms the agent as its formation is

## Observation
`world::add_player` gives the agent back the arms and the mount of its formation. A test that put a player's agent on a horse first and seated the player after it was testing a man on foot, and passed.

## Why it matters
A test of a player who rides, or who carries something his formation does not, has to change the agent after the player is seated, and does well to assert that it still holds.
