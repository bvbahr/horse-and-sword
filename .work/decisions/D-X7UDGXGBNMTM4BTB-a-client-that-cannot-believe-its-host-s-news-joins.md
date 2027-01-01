---
status: accepted
date: 2026-12-26
read_if:
  - you change when a client gives its host up
  - you change which snapshots a client takes in
  - you change what a player can do while the host is silent
  - you change what the host does with an avatar whose player sends nothing
refs:
  - core/net/uplink.pmr#take
  - client/served.pmr#join_again
  - client/silence.pmr#listen
  - client/served.pmr#unanswered
  - core/net/snapshot.pmr#vouch
supersedes:
  - D-LUJPAJNBHLTIXKHH
---

# D-X7UDGXGBNMTM4BTB A client that cannot believe its host's news joins again with its key, and listens for as long as its player waits

## Context
A client that did not listen for a while blamed the host for its own absence. The time it stood still counted as the host's silence, and once awake it refused every snapshot, since each lay further ahead than a host could have got in the silence it had counted. Reckoning with the time it had stood still cured that only where the clock runs on meanwhile; on Linux it stands still while the machine sleeps. And a client that had given its host up was deaf, so a link that failed for six seconds cost the player their battle.

## Decision
- News from further on than the counted silence explains is neither believed nor thrown away for good: the client joins again with the player's key, and believes it once the host has answered to that key.
- The time between two frames counts towards the silence up to `listen_most_ms`; what is beyond that the client stood still for.
- While a player watches, the client listens for as long as they wait. After `silence_ms` it only tells them how to go back (D-S5LQUYPVUUYOOOAD). Any other run ends there.
- The player's avatar stands once nothing has been heard for `extrapolation_ms`: on their screen when the host is silent, as the soldiers do, and on the host when the player is, which their screen takes from the host's own word (D-AGRXALHK7P2ESDDY). One value says it for both.

## Why
Only the host that gave the key knows it, so it alone can tell its own news from a stranger's or a damaged datagram's, without any clock. A bounded share of each frame's time keeps the wait near `silence_ms` for a run that no one watches, where counting frames would keep a slow client waiting far longer. A player can judge better than a limit whether their friend's machine or the link will be back, and to listen costs nothing. An avatar that walks on alone on one side of the link jumps by all it walked when the other is heard again, or dies among an enemy its player never saw. At the loss we test with, no player meets so long a gap by chance.

## Consequences
- On a wireless link that loses everything for longer than that, a runner's avatar stops for the rest of the gap and is set back a little.
- Comrades on the march still shove an avatar that stands, so a player cut off in a marching company finds theirs some metres on.
- What a player asks of a host that does not answer is dropped after `silence_ms`, or it would pile up.
- A host gone on from an older save is not taken for silent: the client begins anew with it (D-VIJVYGYC4EQGGEWJ).
