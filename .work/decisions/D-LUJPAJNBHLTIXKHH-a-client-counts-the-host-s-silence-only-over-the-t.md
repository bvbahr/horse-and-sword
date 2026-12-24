---
status: accepted
date: 2026-12-24
read_if:
  - you change when a client gives its host up
  - you change which snapshots a client takes in
refs:
  - client/silence.pmr
  - core/net/snapshot.pmr#receive
  - core/net/content.pmr#Snapshot
---

# D-LUJPAJNBHLTIXKHH A client counts the host's silence only over the time it listened

## Context
A client whose own machine stood still for some seconds ended and blamed the host. Two things did it: the time it stood counted as the host's silence, and when it woke it refused every snapshot, since each lay further ahead than a host could have got in the silence a client waits out. So it took its own host for a stranger.

## Decision
The time between two frames counts towards the silence up to `listen_most_ms`; what is beyond that the client stood still for. A snapshot may lie further ahead by as much as the client stood still, until it has caught up.

## Why
A client that did not listen cannot say whether the host spoke. Counting frames, not time, would keep a slow client waiting far longer on a host that is gone; a bounded share of each frame's time keeps the wait near `silence_ms` for any client that draws at all.

## Consequences
A client whose frames take longer than `listen_most_ms` notices a dead host that much later: about five frames in all. On Linux the clock stands still while a machine sleeps, so a client that slept still takes its host for a stranger; saying the join again with the key would tell the two apart without counting time.
