---
status: accepted
importance: cornerstone
date: 2026-12-19
read_if:
  - you are designing campaign time, multiplayer rules or battle entry/exit
refs:
---

# D-56PH74KVVMEHJP6V Co-op only; all players share one mode at any moment

## Context
Owner's kickoff answer `mp-campaign-time`, 2026-12-19: coop only, because all players are at all times in the same map or mode, so campaign time and battle time are exclusive. Made a cornerstone by the owner's kickoff-2 answer `cornerstones` (choice `coop-same-mode`), 2026-12-19.

## Decision
The game is co-op only. At any moment all players are in the same mode: the campaign map or a battle.

## Why
Campaign time and battle time then never run side by side, which removes the time discrepancy a shared campaign otherwise has to model, and with co-op there is no inter-player trust problem to design around.

## Consequences
No campaign-time dilation, battle bubbles (a time model for large servers) or per-player time models are needed, and these battle bubbles are not the campaign bubble of D-BZVOT3EJ4VEIE3NI, the area around a player where parties re-decide between daily ticks, and no competitive or adversarial multiplayer is designed for.
