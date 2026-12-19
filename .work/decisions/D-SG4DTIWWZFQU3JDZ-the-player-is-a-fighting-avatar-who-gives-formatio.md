---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are choosing netcode, animation scope, battle control or order handling
refs:
---

# D-SG4DTIWWZFQU3JDZ The player is a fighting avatar who gives formation orders

## Context
Owner's kickoff answer `player-role`, 2026-12-19: avatar. The owner commented that latency in orders is not that important, because a commander's orders would be delayed in reality too.

## Decision
In battle the player is a fighting avatar who also gives formation orders.

## Why
It is the genre's core fantasy, and the order-latency concern that would favour a commander role is judged small. Which netcode model fits is for the S-net spike to settle.

## Consequences
Animation and melee scope must support a fighting avatar; order latency is acceptable by design, and the netcode model is left to the S-net spike.
