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
In: the coop battle and its host; seats in battle content naming the formations they command; the host refusing orders for formations a seat does not command; march and hold orders from the client, with markers; a fallen avatar's take-over, which the client follows.
Out: the AI side and the frozen formations' release (s-ai-side, slice 7); seating and the join protocol (s-join); melee input (slice 4).

## Context & constraints
s-join changes the join protocol in parallel; this slice keeps to which formations a seat commands and the order path, and merges what s-join has merged before it reports. The sim stays pure: the take-over is a serial phase at the start of the tick.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Evidence: screenshots, the order budget and bench:battle on deb19, the hash at 1 and 4 threads on coop.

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
- 2026-12-20 seats command formations in battle content; the host admits a seat's orders for its own formations only; march and hold orders; the take-over in the sim; the coop battle and host, and the net bench's eight on it
- 2026-12-20 the client orders its formations (select, march under the cursor, hold) with markers, and follows its avatar into the soldier it takes over; the snapshot names the avatar's agent
- 2026-12-20 merged s-join: the client's seat and formations come from the host's accept and the content both ends hold; the smoke gives an order from the client (render_gate_command)
