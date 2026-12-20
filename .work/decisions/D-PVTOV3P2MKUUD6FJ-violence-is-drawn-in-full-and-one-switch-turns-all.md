---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you draw blood, wounds, dismemberment or any graphic violence
  - you add a player setting that hides content
refs:
---

# D-PVTOV3P2MKUUD6FJ Violence is drawn in full, and one switch turns all of it off

## Context
Asked where dismemberment belongs (2026-12-20), the owner answered: "i think we need a total-off switch for graphic violence; but as for myself, i want full graphics - blood splatter, gore, dismemberment etc; blood particles, decals, texture shaders and perhaps even we'd add innards; an initial stab at it could be a slice after [s-chop-thrust]".

## Decision
The game draws violence in full by default: blood splatter and particles, blood decals on the ground and bodies, dismemberment, and later innards. Each player has one switch, on their own client, that turns all graphic violence off at once: no blood, no severed limbs, bodies fall whole. It changes only what that client draws, never the battle.

## Why
- Full gore is the owner's taste for the game's look.
- One total switch, not a set of partial ones, is what makes the game showable to anyone who must not see it; a partial switch would leave something through.
- Keeping it client-side keeps every player's battle the same, so co-op and the determinism hash are untouched by it.

## Consequences
- Every effect that shows violence has to check the switch; a new one that does not is a bug.
- What the host sends about a kill (which blow killed, where) is sent whatever the switch says; the client decides what to draw.
