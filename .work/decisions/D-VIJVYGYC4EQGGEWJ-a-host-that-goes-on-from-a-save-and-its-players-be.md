---
status: accepted
date: 2026-12-31
read_if:
  - you count something at both ends of the link
  - you change what happens when a host is started again
refs:
  - core/net/uplink.pmr#restart
  - core/net/fight.pmr#restart
  - core/net/seating.pmr#sit
---

# D-VIJVYGYC4EQGGEWJ A host that goes on from a save and its players begin anew together

## Context
A host that goes on from a save may be behind what its players have seen. A client then took its news for old until the host had caught up, and the host waited for ever for the number of an order it had lost, so nothing that player ordered or struck was heard again.

## Decision
A client that hears of a new run of its host leaves the battle it shows and asks for its place as it did at the start, and the host begins that seat anew at the same moment. Each end builds everything it counts from the accept.

A client asks for its place through every silence, and never stops to ask because of what was refused without a signature.

## Why
- To mend each count by itself would need a rule for every one, and the next one added would be forgotten.
- Whatever a new run may bring, other content, a full battle, a lost place, is answered as it is at a first join.
- A client whose host was started again has no other sign of it: its commands are sealed for a run that is over, and no host answers a command.

## Consequences
- The player sees the empty field for a moment, and what they ordered last may be gone, as after any long silence.
- A player who sat down after the last save reads that their place is gone when the host crashed and went on from it. They start the game again and get a place if one is free.
