---
created: 2026-12-22
---

# B-OIYQRHZWB3FLXWFN Auto-clear expired server-side cocked blow in fight::hear

## Why
In `core/net/fight.pmr`, a player's server-side cocked-blow state (`at.press`) stays live until a release, guard, or clear event arrives. If a client holds a blow past `melee::Melee.hold_ticks` without sending a release or guard packet (e.g., packet loss or disconnect edge), the stale cocked state lingers until another combat event resets it.

## Done-when
- Server-side `fight::hear` / per-tick upkeep automatically clears `at.press` once `tick - at.press_tick > hold_ticks`, matching the client-side hold timeout without relying on an extra packet.
- Unit test in `core/net/fight_test.pmr` (or `room_test.pmr`) covers an unreleased held blow expiring past `hold_ticks`.

## Notes
Harvested from `U-HUEEH5D7D2CRGMZU` (`slice/s-company-brains`, Round 2 review edge case). Check `core/net/fight.pmr` (`hear`, `AvatarAt.press`) and `core/battle/melee.pmr` (`hold_ticks`).
