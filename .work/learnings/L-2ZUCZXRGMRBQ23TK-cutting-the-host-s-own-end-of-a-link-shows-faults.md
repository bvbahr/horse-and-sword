---
date: 2026-12-25
read_if:
  - you test the netcode with links cut in network namespaces
refs:
---

# L-2ZUCZXRGMRBQ23TK Cutting the host's own end of a link shows faults a home network does not have

## Observation
Taking down the host's own end of a link in a network namespace flushes its neighbour entries, so that its sends are refused or queued. In a home network with a switch or an access point between them, a player who is cut off leaves the host's end up and nothing is refused: over six cases of 60 s no send was, and the other players had at least 19 snapshots in any second.

## Why it matters
A fault seen only with the host's own end down, such as one player starving the others, may not be there in a real network. Test with a bridge between host and players, and cut the player's side.
