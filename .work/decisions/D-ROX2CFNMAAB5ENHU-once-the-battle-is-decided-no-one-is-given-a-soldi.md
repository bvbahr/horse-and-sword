---
status: accepted
date: 2026-12-25
read_if:
  - you change who may be handed to a player, or what goes on after a battle is decided
refs:
  - core/battle/sim.pmr#takeable
  - core/battle/world.pmr#World
---

# D-ROX2CFNMAAB5ENHU Once the battle is decided no one is given a soldier

## Context
A battle goes on after it is decided, and a fallen player could still take a soldier in it, by the key or because a wait ran out. The prompt told them so.

## Decision
Once the battle is decided no one is given a soldier: not by the key, not by a wait already running, not a seat nobody plays, whether the fall came before the decision or after. Whoever holds a standing soldier keeps him, over a rejoin too, and may still give him up, for good.

The battle's outcome is part of the world's state, so that one rule says who may be handed to a player, for the take-over and for what the host tells a fallen player alike.

## Why
The owner: give no more soldiers once it is decided (drive-calls/2026-12-25e-after-the-battle, 2026-12-25). There is nothing left to win, and what the prompt says is then simple and true.

## Consequences
A client hears of the decision by its own datagram, sent each second. When one is lost, a fallen player may read for that second that none of their soldiers is left, where soldiers stand.
