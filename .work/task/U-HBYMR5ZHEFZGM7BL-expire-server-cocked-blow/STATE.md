---
phase: execute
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
Launch Slot 2 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/expire-server-cocked-blow` to implement server-side expired cocked-blow cleanup and regression tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
