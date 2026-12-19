---
date: 2026-12-19
read_if:
  - you add a network transport or choose between TCP and UDP
  - you evaluate pomar's std for networking
refs:
  - core/net/c/udp.c
---

# L-PQ22PYD7BFSTAY45 FFI (library): pomar's std/net has no UDP, so a game that wants datagrams writes its own socket shim

## Observation
std/net of pomar 0.1.2 offers connections and listeners over TCP only; nothing in its std or docs mentions UDP. The battle netcode needs datagrams (a lost snapshot must not stall the next), so UDP is our own C shim.

## Why it matters
Evidence for the language evaluation: networking beyond TCP is the game's to write. The shim is small, so the cost is in owning it (truncation, connection-reset reports on Windows) rather than in writing it.
