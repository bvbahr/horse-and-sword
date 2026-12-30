---
status: accepted
date: 2026-12-30
read_if:
  - you change what a snapshot says of an agent, or add news that concerns only riders
  - you change how a rider other than the player's own is drawn turned
refs:
  - core/net/agent_code.pmr#RIDING_BITS
  - core/net/snapshot.pmr#riding_of
  - client/served.pmr#turned_by
---

# D-ENUIUY3IVI5AEW4W A client is told how each rider is turned against his horse, and only riders pay for it

## Context
A client knew only which way a horse faces, and drew every rider but the player's own facing the horse's nose. A rider with a sword stands side-on to his foe and would have been seen striking the air 50 degrees away.

## Decision
A snapshot tells of each living rider how far he is turned from his horse's heading, in 32 steps of the full circle, and holds the step last told until the turn is a little past its edge. Only riders pay for it: one bit that used to say that a horse stands stopped says that somebody rides, and what is said of riders comes behind it.

## Why
A stance bit more would have cost every man on foot, and leaving the reader to work out from content who rides lets the two sides disagree. 64 steps cost about 1.7 times the bits for an error nobody can see at fighting distance. Without the hold a rider twitched by a step several times a minute. The turn goes against the horse and not as a second facing, since most riders face as their horse does and then nothing is sent.

## Consequences
The two directions are rounded apart, so a rider who holds his aim while his horse turns under him sways by some 4 degrees, 10 at worst in twenty. Whatever else is to be told of riders alone goes behind the same bit.
