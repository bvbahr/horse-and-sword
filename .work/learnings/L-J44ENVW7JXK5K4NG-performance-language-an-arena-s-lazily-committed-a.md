---
date: 2026-12-19
read_if:
  - you run a long simulation in one process or choose an allocation strategy
refs:
  - bench/net/rig.pmr
---

# L-J44ENVW7JXK5K4NG Performance (language): an arena's lazily committed address space let eight machines keep every datagram for 40 s with no allocator tuning

## Observation
The netcode bench runs eight machines in one process for 40 simulated seconds and never frees a datagram. The arena allocator's address space is committed lazily, so this needed no tuning.

## Why it matters
Evidence for the language evaluation: for bounded runs, never freeing is a cheap and sufficient strategy in pomar.
