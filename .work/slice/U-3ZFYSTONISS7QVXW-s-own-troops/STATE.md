---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A new co-op scenario has at least 8 formations a side and names, for each of 8 seats, the formations that seat owns (D-LKWEVU5MVMZVUFT5); the formations of empty seats are frozen until s-ai-side (slice 7) runs them
  - A player gives orders to their own formations from the client, and the host refuses an order for any formation the seat does not own
  - 'Orders from the client keep M0''s budget under M0''s link: an order shows within 250 ms at p99 and the upload is at most 3 Mbit/s a player (D-SI2UIL3H3IARI4KM)'
  - A fallen avatar keeps giving orders and, after a delay set in content, takes over a living soldier on foot of its own formations, which the client then steers and follows (D-RB4TO5AOHJ4AFRBW)
---

# slice/s-own-troops

## Purpose
Each player commands their own formations from the client on a co-op scenario, and a fallen avatar keeps commanding and then takes over one of their soldiers

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
