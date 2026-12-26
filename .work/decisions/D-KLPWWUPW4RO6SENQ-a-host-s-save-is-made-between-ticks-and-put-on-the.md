---
status: accepted
date: 2026-12-24
read_if:
  - you change when or how a host saves
  - you change what decides a seat's formations or avatar
refs:
  - core/save/writer.pmr
  - core/save/disk.pmr
  - core/net/room.pmr
---

# D-KLPWWUPW4RO6SENQ A host's save is made between ticks and put on the disk by a thread of its own, and names its seat map

## Context
A host's save was written on its own thread between two ticks and renamed into place without waiting for the disk, so a power cut could leave neither the old save nor the new. Waiting for the disk adds a time the game does not bound.

## Decision
The bytes are made on the host's thread, between two ticks, and put on the disk by a thread of the save's own, one save at a time. One that falls due while another is still being written is skipped and said. The save the run ends on is waited for. The host's save also carries a mark of its seat map, and is refused under another, even where edited content is accepted.

## Why
On this machine's fast disk waiting costs little in the middle (2 to 15 ms) and much at the tail: single writes took 113 and 125 ms, and a spinning disk would take a tick or more each time, once a minute, for every player at once. With a disk made 2.5 s slow the battle did not lose a tick.

The seat map needs a mark of its own because the content digest cannot hold it: a client that joins never loads the hosting and could not agree on it, and accepting edited content lets any difference of the digest by, which is just when a changed seat would slip in.

## Consequences
Making the bytes still holds the battle, for about a millisecond with 5,000 soldiers, which leaves the tick beside it within its limit; a larger battle or a save that holds more would bring back the question of making them elsewhere. The save's memory is set by the size of the battle when the server starts, about seven times what a save takes; one that outgrew it would end the host.
