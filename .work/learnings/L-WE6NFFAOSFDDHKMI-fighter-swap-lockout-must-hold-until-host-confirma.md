---
date: 2026-12-28
read_if:
  - you change client weapon swap handling, post-swap combat inputs (including ranged draw/loose), or Fighter timestamp flooring
refs:
  - core/net/fighter.pmr#swapping
  - core/net/fighter.pmr#reconcile_slot
  - core/net/fighter.pmr#stamp_at
---

# L-WE6NFFAOSFDDHKMI Fighter swap lockout must hold until host confirmation and floor post-swap stamps at completion

## Observation
Under packet loss, intermediate snapshots carrying the host's swapping flag can be dropped while the local predicted swap timer expires ahead of host swap completion; conversely, when completion arrives, the client's interpolated view clock normally lags host ticks. Gating client combat actions without including pending swap confirmation allows premature Guard or Draw events that the host rejects while the client holds them locally, and emitting post-swap events at the unfloored lagging view clock causes host fight::Judge to reject them against swap_until.

## Why it matters
Keeping pending swap confirmation inside the shared Fighter.swapping predicate and flooring post-swap stamps at the authoritative completion tick keeps host and client aligned across both melee and future ranged bow draw and loose inputs without extra round-trips.
