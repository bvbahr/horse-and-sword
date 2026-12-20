---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A client on one LAN machine joins a host on another by address (client --join host:port, host --address), and single player goes through the same join over the loopback
  - Every datagram starts with a prefix whose layout never changes (protocol id, version); a client of another version or another content digest is refused with a reason it shows
  - Accept carries the seat and the roster (each formation's side, unit and agents); the client builds the battle from it, not from spawning its own content
  - The host hands each player a lasting key at join; client-to-host datagrams carry it, one without a valid key is dropped, and a valid key from a new address moves that seat
  - The host sends from the address it serves on (B-2J6JODETGNK7Q6GS)
  - The time from starting the client to its first snapshot is measured on the LAN, with the join's round trip in it
---

# slice/s-join

## Purpose
Players join a host on another machine by address, through the session layer's join (D-UMJTEI2HUZCMKOKL), and learn the battle from the roster the host sends

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-TOCQUX5LCQ72PTCX Send the roster at join

### Why
The host sends each agent's side and unit at join; today the client spawns the battle from the content both ends hold to learn it.

### Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

### Notes
TODO


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
