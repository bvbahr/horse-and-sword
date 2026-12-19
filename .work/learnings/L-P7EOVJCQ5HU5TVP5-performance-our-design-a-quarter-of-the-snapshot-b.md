---
date: 2026-12-19
read_if:
  - you tune the snapshot encoder's bandwidth or datagram count
refs:
  - core/net/snapshot.pmr
---

# L-P7EOVJCQ5HU5TVP5 Performance (our design): a quarter of the snapshot bytes are headers because blocks with different baselines cannot share a datagram

## Observation
About 27 % of a player's bytes are headers: 28 B of IP and UDP plus the snapshot's own header on every datagram, since blocks that diff against different baselines are sent in separate datagrams.

## Why it matters
Merging blocks into shared datagrams is the next bandwidth lever, and one that costs no fidelity. Sending every block every snapshot instead was no better for latency and cost more.
