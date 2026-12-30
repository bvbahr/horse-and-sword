---
date: 2026-12-30
read_if:
  - modifying client/served.pmr reaction activation, PendingStruck expiry, Checked verdicts, handover/rejoin fencing, or alive-to-dead cleanup
refs:
  - client/served.pmr#activate_struck
  - client/served.pmr#activate_verdict_checked
  - client/served.pmr#answered
  - client/served.pmr#seat_players
  - client/served.pmr#view_with_prev
---

# L-3YT5XD6XZHHKUFOZ Split-clock reaction expiry, post-place verdict activation, and rejoin fencing in client/served

## Observation
Four edge-case interactions surfaced while integrating the reaction correlator into `client/served.pmr`: delayed judgements (`judge_tick > land`) can outlive the HUD flash window around `land` while still being fresh for reaction correlation; activating local `Checked` verdicts before snapshot placement allows the first post-rejoin snapshot's implicit stale gap to erase the fresh `Checked` entry (`origin_tick == 0`) while `checked_land` already advanced; delayed avatar takeovers (`word.owned_since < tick`) must propagate `owned_since` into both avatar embodiment and player seating so post-fence ticks stay coherent; and running alive-to-dead correlation cleanup before snapshot ingestion on a dying tick breaks `last_react` latching and monotonic backward-tick guards.

## Why it matters
Future changes to `PendingStruck` eviction or pruning must keep the HUD flash expiry around `land` separate from the reaction freshness window around `max(land, judge_tick)`. Rejoin handling in `answered` must fence `checked_land` and pending `Checked` entries alongside stale resets, anchor placed standing tracks below `silent_floor`, and run `activate_verdict_checked` only after `place` and `show_stops`. Death cleanup in `view_with_prev` must follow `on_snapshot(..., standing = false)` on alive-to-dead transitions only, avoiding per-frame corpse scans. These constraints hold as long as `Served` fuses early `fight::Down` events with interpolated 20 Hz snapshots across handover and rejoin gaps.
