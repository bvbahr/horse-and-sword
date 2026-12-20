---
status: accepted
date: 2026-12-20
read_if:
  - you change what happens when a player gives a soldier back or takes one
refs:
  - core/battle/sim.pmr#relieve
---

# D-PQ6D7VC7AEH45S56 Giving a soldier back hands it to the AI and restarts the take-over delay

## Context
s-spectate made the take-soldier key toggle: a player steering a soldier can give it back and fly again.

## Decision
A soldier given back goes to the AI, and the player is the fallen avatar again. Giving one back restarts the take-over delay; the clock runs while the player flies, so asking again after it has run takes a soldier at once.

## Why
- Without the restart the toggle would let a player hop from soldier to soldier at once, picking whoever is best placed.
- The soldier fights on under the AI, so giving it back costs the side nothing.

## Consequences
- The delay is content (take_over_s); a change to it changes how often a player can change soldiers.
