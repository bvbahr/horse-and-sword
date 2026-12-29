---
date: 2026-12-29
read_if:
  - you reuse an enum like fight::Fate across wire or save records with different legal subsets
refs:
  - core/net/fight.pmr#valid_struck_fate
  - core/net/fighter.pmr#hear
---

# L-4PU2EAKHZNNTO6MJ Enforce narrower wire and save enum subsets at decode, restore, and deduplication entry

## Observation
When a shared enum such as fight::Fate permits Miss on Verdict but only Hit or Blocked on Struck, reusing the broad enum decoder accepts impossible Struck(Miss) records on the wire and in saves. Rejecting invalid subset values via a dedicated predicate at wire decode, save restore, and fighter::hear before deduplication keeps corrupted records from poisoning fighter.heard or telemetry.

## Why it matters
An unvalidated Struck(Miss) entry accepted into fighter.heard suppresses subsequent legitimate notifications for the same attacker, victim, and landing tick and skews blocked telemetry.
