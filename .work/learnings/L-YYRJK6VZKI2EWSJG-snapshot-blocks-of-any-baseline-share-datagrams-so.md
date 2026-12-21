---
date: 2026-12-21
read_if:
  - you tune the snapshot encoder's bandwidth or datagram count
refs:
  - core/net/snapshot.pmr
  - core/net/agent_code.pmr#put_tag
---

# L-YYRJK6VZKI2EWSJG Snapshot blocks of any baseline share datagrams, so a loss takes most of a snapshot and headers take little

## Observation
Each block carries its own tag, so blocks of any baseline share a datagram and a snapshot of a 5,000-agent battle is 1 datagram at p50, 16 at the join. Headers fell from about 35 % of the bytes to about 4 %, tags not counted. Before, blocks of different baselines went apart, in about 34 datagrams.

## Why it matters
There is little left to win from headers. A lost datagram now usually costs a client the whole snapshot, where it cost a few blocks, so a change that makes blocks depend on each other costs more than it did.

It takes the place of L-P7EOVJCQ5HU5TVP5.
