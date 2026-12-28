---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Server-side `fight::hear` / per-tick upkeep automatically clears `at.press` once `tick - at.press_tick > hold_ticks`, matching the client-side hold timeout without relying on an extra packet.
  - Unit test in `core/net/fight_test.pmr` (or `room_test.pmr`) covers an unreleased held blow expiring past `hold_ticks`.
---

# task/expire-server-cocked-blow

## Purpose
Ensure server-side cocked-blow state (`at.press` in `core/net/fight.pmr`) expires cleanly without relying on a subsequent release, guard, or draw packet, while preserving legal delayed releases within `judge.rewind`, foe-wary memory, and save/resume parity.

## Scope
In: auditing `at.press` lifecycle across `core/net/fight.pmr` (`hear`, `judge`, `get`/`put`, `Cock`/`Way`/`Blow`/`Guard`) and `core/battle/sim.pmr` (`w.cocked`), clearing expired `at.press` automatically once no admissible release can arrive (and rejecting stale `Way` changes past `w.melee.hold_ticks`), plus focused unit tests in `core/net/room_test.pmr` (or `fight_test.pmr`) covering unreleased timeout, stale `Way` rejection, legal delayed `Blow` under RTT within `judge.rewind`, `wary` guard retention, and save/resume byte-for-byte parity.
Out: wire protocol or save format version bumps, changing `melee::Melee.hold_ticks` tuning, or changing client combat controls/crosshair behavior.

## Context & constraints
- `D-KSMQEL3N5LEDM44G`: the host judges every player's blow and every blow at an avatar.
- `D-FGZVB444O5T66XOK`: own melee — the client predicts the swing, the host rewinds hits and blocks.
- `D-PQKRP7TP742ZRI5A`: individual combat brains share player-AI combat rules (wary foe guard memory across dropped blows).
- `L-H5BXNV5745ZCP2GS`: Save restore (`fight::get`) reconciles `at.press` with `EditedContent` and `cancelled_cock`; `can_release` checks `at.press + w.melee.hold_ticks >= max(w.tick - judge.rewind, at.owned_since)`.
- `L-JLDAPWY3HWKDUM62`: a guard raised and lowered within one tick gives up a drawn-back blow.
- `L-WOHG5J7H6X2YY4HE`: saves hold only state read by the next tick; `save:resume` compares final saves byte-for-byte.
- Must keep `net:hash` (`0x9794cfeb499a165c`) and `save:resume` bit/byte-identical and avoid any save or handshake version bump.

### Origin
Promoted from backlog: B-OIYQRHZWB3FLXWFN Auto-clear expired server-side cocked blow in fight::hear

### Why
In `core/net/fight.pmr`, a player's server-side cocked-blow state (`at.press`) stays live until a release, guard, or clear event arrives. If a client holds a blow past `melee::Melee.hold_ticks` without sending a release or guard packet (e.g., packet loss or disconnect edge), the stale cocked state lingers until another combat event resets it.

### Done-when
- Server-side `fight::hear` / per-tick upkeep automatically clears `at.press` once `tick - at.press_tick > hold_ticks`, matching the client-side hold timeout without relying on an extra packet.
- Unit test in `core/net/fight_test.pmr` (or `room_test.pmr`) covers an unreleased held blow expiring past `hold_ticks`.

### Notes
Harvested from `U-HUEEH5D7D2CRGMZU` (`slice/s-company-brains`, Round 2 review edge case). Check `core/net/fight.pmr` (`hear`, `AvatarAt.press`) and `core/battle/melee.pmr` (`hold_ticks`).


## Next
Finalize and close `U-HBYMR5ZHEFZGM7BL`.

## Evidence
- **Commit:** `8782b2f` (`core/net/fight.pmr`, `core/net/fight_test.pmr`, `core/net/room_test.pmr`, `+528/-4`, no save or wire version bump), merged `--no-ff` cleanly into `main`.
- **Behaviour verified:** Unified `press_admissible` / `expire_press` across `fight::hear`, `fight::judge`, and `fight::get` (`EditedContent`), clearing `at.press` (and any residual `w.cocked`) once `at.press + w.melee.hold_ticks < max(w.tick - judge.rewind, at.latest_stamp)` or on avatar death while preserving `wary` foe-read memory (`drawn_*`) and guarding `Way` against stamps past `at.press + w.melee.hold_ticks` during the rewind grace window.
- **New regression tests (6):** `test_expired_press_clears_without_extra_packets_and_guards_way_and_death` (`fight_test.pmr`), `test_unreleased_cocked_blow_expires_automatically_past_hold_plus_rewind`, `test_stale_way_rejected_during_rewind_grace_without_turning_reader`, `test_delayed_blow_at_inclusive_hold_boundary_succeeds_up_to_rewind`, `test_wary_foe_memory_survives_auto_expired_cocked_blow`, `test_save_resume_parity_across_cocked_blow_expiry_boundary` (`room_test.pmr`).
- **Independent review (`astra`):** Round 1 (`horse-and-sword.expire-server-cocked-blow-review`) returned **APPROVE** (0 High · 0 Medium · 0 Low).
- **Full verification gates on merged `main`:** `mise run check` PASS (`core` 313/313, `client` 220/220, remaining suites 3/3, 2/2, 3/3; `[check:records] ok (1 root)`, `pomar fmt --check`, REUSE clean), `mise run check:traps` PASS (`313/313`), `mise run net:hash` PASS (`0x9794cfeb499a165c` 1t/4t), `mise run save:resume` PASS (`300/300` × 4, byte-identical final saves `5075536 B`, `5075536 B`, `1127946 B`, `3288500 B`), `mise run smoke` PASS on `8782b2f` (`282.35s`).

## Harvest
- [x] learning: `L-WB6SSS4YZYPVMLDN` — Server cocked-blow expiry must trail hold_ticks by judge.rewind while blocking stale Way events
