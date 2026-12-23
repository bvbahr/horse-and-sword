---
status: accepted
date: 2026-12-20
read_if:
  - telling clients which seats players hold
  - changing the snapshot header
refs:
  - core/net/header_code.pmr
  - core/net/room.pmr#players
---

# D-RJJ52LDH4DR5Q72R Who holds which seat rides in every snapshot's lead datagram

## Context
Clients must know which seats players hold, and which soldier each steers, to mark players' avatars (D-L4D3JETRYKL32WPX); seats change hands on take-over, leave and silence.

## Decision
The host repeats the seat map (a bit per held seat and each one's agent) in the lead datagram of every snapshot. It names the agents of the seats the AI holds as well, since a captain's gear hangs on the seat and not on who plays it.

## Why
At most 33 bytes a snapshot, it heals itself when a datagram is lost and needs no reliable channel or acknowledgements, unlike a roster at join plus change events; the fight datagram is not sent every tick.

## Consequences
Protocol version 5. A lost lead datagram leaves the map one snapshot stale.
