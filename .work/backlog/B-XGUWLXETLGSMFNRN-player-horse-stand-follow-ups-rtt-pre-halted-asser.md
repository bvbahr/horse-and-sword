---
created: 2026-12-28
---

# B-XGUWLXETLGSMFNRN Player horse stand follow-ups: RTT pre_halted assertion and post-stand body_turns_mps snap

## Why
Two small follow-ups were noted while landing `task/player-horse-stands` (`U-WDOQFFUJIEZZERGP`):
1. Under RTT in `core/net/room_test.pmr:4679-4682`, the test verifies pre-reconcile heading against host heading but does not also assert `pre_halted` against the current host timer after the initial stop arrival (`astra` Verification Pass 1 Low note).
2. Because `courser` accelerates by `10.0 / 30 = 0.333 m/s` in a single tick (above `body_turns_mps = 0.3 m/s`), resuming from a stand while holding a drive direction far from the pivoted camera heading (or overlapping a fresh rank on the exact resume tick) can snap horse heading toward the new velocity vector on `stand_ticks + 2`.

## Done-when
- RTT reconciliation test in `core/net/room_test.pmr` asserts `pre_halted` against the host timer after stop arrival
- Post-stand first-tick acceleration heading transition across `body_turns_mps` is checked if mounted steering feel is tuned

## Notes
Harvested from `U-WDOQFFUJIEZZERGP` (`task/player-horse-stands`).
