---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - changing melee over the network
  - changing the fight datagram or the handshake
refs:
  - core/net/fight.pmr
  - content/net/net.json
---

# D-KSMQEL3N5LEDM44G The host judges every player's blow and every blow at an avatar

## Context
D-FGZVB444O5T66XOK sets the budget: a player's own result within 2 frames of the landing, a block shown at once, judging early.

## Decision
The host judges a player's blow from the screen it was struck on (when, and where the avatar stood, within limits), and a blow at an avatar against the guard its player held at the landing, waiting for that player's word at most `hold_ms`. Verdicts travel as their own datagram kind, repeated until acknowledged.

## Why
Co-op has no human opponent to cheat, so judging from the striker's screen meets the budget over a 100 ms link without client authority over the world; one judge on the host keeps every machine's outcome the same.

## Consequences
A hit on an avatar shows only when the host's word comes (p99 157 ms after the landing under M0's link). The handshake moved to version 4.
