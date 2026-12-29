---
date: 2026-12-29
read_if:
  - you call core/net/snapshot.pmr#receive or change Client.owed growth
refs:
  - core/net/snapshot.pmr#receive
---

# L-7DDFDDQFN5TAOPBL Pass a persistent arena allocator to snapshot Client.receive

## Observation
Client.receive grows the persistent client.owed table once it exceeds its initial 64-entry capacity, so passing a per-tick wiped scratch allocator frees live client state on the next tick.

## Why it matters
Callers that reuse a transient scratch arena for incoming datagrams risk use-after-reset corruption whenever snapshot ack tracking grows past 64 entries.
