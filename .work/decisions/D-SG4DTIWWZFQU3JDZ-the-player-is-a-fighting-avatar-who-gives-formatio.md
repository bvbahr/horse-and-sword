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
The owner chose this on 2026-12-19 in the kickoff sheet. Latency in orders is acceptable, because a commander's orders would be delayed in reality too. So troop AI can use latency-tolerant netcode, while only the avatar needs prediction.

## Decision
In battle the player is a fighting avatar who also gives formation orders.

## Consequences
Troop AI can tolerate latency, so the avatar is the only part that needs client-side prediction; animation and melee scope must support a fighting avatar.
