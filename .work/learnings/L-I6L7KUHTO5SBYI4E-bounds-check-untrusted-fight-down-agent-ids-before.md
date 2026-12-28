---
date: 2026-12-28
read_if:
  - you decode or deduplicate incoming fight::Down verdicts or struck notifications in core/net/fighter.pmr
refs:
  - core/net/fighter.pmr#hear
---

# L-I6L7KUHTO5SBYI4E Bounds-check untrusted fight::Down agent IDs before mutating the fighter.heard dedup ring

## Observation
`core/net/fighter.pmr#hear` stores incoming `Struck` entries in a fixed-capacity deduplication ring (`fighter.heard`). If out-of-bounds `attacker` or `victim` IDs from a malformed datagram are inserted before validation, a burst of invalid entries evicts legitimate deduplication history and causes retransmitted hits to double-count in telemetry, blow logs, and skill bouts.

## Why it matters
Always validate untrusted agent indices against the battle's roster size before mutating any fixed-capacity client deduplication buffer; this holds whenever a network decoder feeds a bounded ring or cache.
