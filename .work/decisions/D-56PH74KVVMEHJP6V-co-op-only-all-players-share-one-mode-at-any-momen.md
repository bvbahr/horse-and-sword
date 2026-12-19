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
Owner's kickoff answer `mp-campaign-time`, 2026-12-19: coop only, because all players are at all times in the same map or mode, so campaign time and battle time are exclusive.

## Decision
The game is co-op only. At any moment all players are in the same mode: the campaign map or a battle.

## Why
Campaign time and battle time then never run side by side, which removes the time discrepancy a shared campaign otherwise has to model, and with co-op there is no inter-player trust problem to design around.

## Consequences
No campaign-time dilation, battle bubbles or per-player time models are needed, and no competitive or adversarial multiplayer is designed for.
