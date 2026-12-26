---
status: accepted
date: 2026-12-26
read_if:
  - you change when a client gives its host up
  - you change which snapshots a client takes in
  - you change what a player can do while the host is silent
refs:
  - client/rejoin.pmr#asks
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
- While a player watches, the client listens for as long as they wait. After `silence_ms` it only tells them how to close the game. Any other run ends there.
- The player's own avatar stands once the host has been silent for `extrapolation_ms`, as the soldiers do.

## Why
Only the host that gave the key knows it, so it alone can tell its own news from a stranger's or a damaged datagram's, without any clock. A bounded share of each frame's time keeps the wait near `silence_ms` for a run that no one watches, where counting frames would keep a slow client waiting far longer. A player can judge better than a limit whether their friend's machine or the link will be back, and to listen costs nothing. An avatar that walks on alone has to be thrown back by all it walked.

## Consequences
- While the link is cut and the host runs on, the host repeats the player's last input until the seat falls silent (`seat_silence_ms`), so a player who ran finds the avatar some 9 m from where they left it.
- What a player asks of a host that does not answer is dropped after `silence_ms`, or it would pile up.
- A host gone on from an older save is taken for silent until its tick has passed the client's.
