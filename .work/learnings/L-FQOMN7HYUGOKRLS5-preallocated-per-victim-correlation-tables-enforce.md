---
date: 2026-12-30
read_if:
  - modifying client/react_tables.pmr or adding bounded per-agent correlation tables with dead-agent cleanup
refs:
  - client/react_tables.pmr#ReactTables
---

# L-FQOMN7HYUGOKRLS5 Preallocated per-victim correlation tables enforce O(1) inactive no-ops via private active counters

## Observation
Keeping bounded global reaction correlation arrays (`early_reacts`, `settled_ticks`, `pending_blocked`) behind private fields paired with per-victim active counters guarantees O(1) zero-scan cleanup and lookup for inactive or fallen victims, without requiring callers to track active bits separately.

## Why it matters
Without private counter invariants enforced across every insertion, retirement, age expiry, and cross-victim cap eviction, dead corpses either trigger linear per-frame scans over global tables or drift out of sync with evicted entries. This holds whenever per-agent correlation state lives in bounded shared tables rather than per-agent inline buffers.
