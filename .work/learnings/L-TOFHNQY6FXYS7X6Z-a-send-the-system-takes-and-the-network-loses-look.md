---
date: 2026-12-25
read_if:
  - you want the host to notice that a player cannot be reached
refs:
  - core/net/serve.pmr#post
---

# L-TOFHNQY6FXYS7X6Z A send the system takes and the network loses looks to the host like one that arrived

## Observation
A datagram the system takes and that never arrives looks to the host like one that did. Only a send the system refuses, for want of a route or a neighbour, tells it that a player is out of reach.

## Why it matters
A player whose cable or access point fails is not out of reach by the host's sends; it is their silence that gives the seat away. A rule that waits for refused sends covers the host's own end of the link and little else.
