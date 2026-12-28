---
status: accepted
date: 2026-12-26
read_if:
  - you change what the host sends a player who does not answer
  - you change when a player counts as out of reach
  - you change how a host makes up the ticks it missed
refs:
  - core/net/snapshot.pmr#in_reach
  - core/net/snapshot.pmr#due_blocks
  - core/net/beat.pmr#makes_up
---

# D-VLJP2HYTE7DP36G7 A player is sent the battle only while they confirm it

## Context
A player who confirmed nothing was sent more, not less: once their baselines had left the host's history every snapshot went out whole, 400 datagrams a second in place of 20. On a home's shared air, or where their address no longer resolved, that took the others' snapshots with it.

## Decision
The host sends a player state only while they confirm it. Once they have been silent for as long as a client carries the battle on without news, they get the block of their own soldier alone, less and less often, until they confirm something, and then all they are owed at once; what became of the blows at them is held back meanwhile and told once they are heard. Ticks played late to make up for a hold-up of the host count toward no one's silence, at most as many as the hold-up lasted.

## Why
What goes to a player who does not hear is lost, and costs those who do. Past the time a client carries on without news its battle stands still, so nothing they still see is lost by sending less. The host's own hold-ups had to be told apart: it plays the ticks it missed faster than anyone can answer, and would have taken every player for gone at once and sent each of them everything. That a tick is late does not tell it, since every tick of a host that stays behind is late.

## Consequences
What is near a player comes back up to a quarter of a second later after a cut than when everything was sent blindly. A player whose way to the host alone fails sees the fight stand still, which the owner accepted (drive-calls/2026-12-25i-dropped-link). One whose answers take 200 ms or more can fall out of reach for a moment after a hold-up of the host.
