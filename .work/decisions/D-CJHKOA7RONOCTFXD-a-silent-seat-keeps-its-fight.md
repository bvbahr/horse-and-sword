---
status: accepted
date: 2026-12-20
read_if:
  - changing what happens when a player falls silent or rejoins
refs:
  - core/net/room.pmr#free_seat
---

# D-CJHKOA7RONOCTFXD A silent seat keeps its fight

## Context
After 3 s of silence the AI takes a seat's formations, and the player may come back with the same client.

## Decision
A seat whose player falls silent keeps its avatar's guard and its fight's numbering; only a new client begins it anew.

## Why
The judge waits for no word past `hold_ms`, so nothing is held up by the silence, and dropping the guard would punish a player for a stalled link.

## Consequences
A player back from a stall strikes on at once.
