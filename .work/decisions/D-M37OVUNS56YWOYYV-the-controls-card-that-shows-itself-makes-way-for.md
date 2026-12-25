---
status: accepted
date: 2026-12-25
read_if:
  - you change when the controls card shows or where it stands
  - you place something a player must read before their first blow
refs:
  - client/card.pmr#step
---

# D-M37OVUNS56YWOYYV The controls card that shows itself makes way for the player's first fight

## Context
The controls card shows itself for a while at every join, and at small windows or larger interface sizes it lies over what the practice HUD says of the player's blows. Shrinking it to clear them everywhere would take its letters to about 8 px.

## Decision
The card that shows itself goes with the player's first strike or guard, or when their soldier falls. Walking does not end it, and one the player asked for stays until they ask it away.

## Why
- Who fights has found the controls they need just then, and wants to read what the blow came to.
- A player walks as they read, so walking says nothing of whether they are done.

## Consequences
- The card may lie over other readouts of a fight, and what must be read before the first blow must stand clear of it.
- Until the first blow it still covers the soldier on a small screen.
