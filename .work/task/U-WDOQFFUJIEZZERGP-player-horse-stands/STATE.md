---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - A player's horse stopped by a spear stands for 0.9 s even while the drive key is held, matching soldiers, and rears cleanly
  - The rider can still strike and guard while the horse stands
  - Client prediction and host agree on the halted stand window and the key-held crowd-push snap is gone
---

# task/player-horse-stands

## Purpose
Make a player's own horse stand for the same 0.9 s window (`horse_stop.stand_ticks`) as a soldier's horse when stopped by an unguarded head-on spear thrust, rearing cleanly while letting the rider keep striking and guarding, and keeping client prediction and host in agreement with no key-held crowd-push heading snap.

## Scope
In: `core/battle/sim.pmr` (halted stand timer and `ridden = false` on mounted player avatars in `check_horse` and player stepping, plus clean state reset on fall/takeover), `core/save/battle.pmr` (validate/restore `ChargePhase.Halted` + `charge_timer` on mounted live player avatars), `core/net/header_code.pmr` / `core/net/serve.pmr` / `core/net/predict.pmr` / `core/net/pilot.pmr` / `client/avatar.pmr` / `client/served.pmr` (communicate remaining stand ticks to client prediction so predicted drive and horse heading stay in lockstep with host and rear animation triggers cleanly), and unit/integration/save/net tests.
Out: AI-vs-AI spear stop timing (already ships; `net:hash` must remain unchanged), player thrust round-trip latency / missed rear rate (`B-BCEEBWD2S6O2XQL2`), and foot-spear lead timing (`B-HQWJ7LSHXAKAGCGN`).

## Context & constraints
- Owner answered `own-horse-stands: stand` on `drive-calls/2026-12-26g-spear-and-blow` (2026-12-27): same 0.9 s stand (`horse_stop.stand_ticks`) as soldiers, while still letting the rider strike and guard.
- `D-2YLXXFG42LOA5CWF`: only an unguarded head-on thrust stops a horse; a shielded thrust does not.
- `D-E22YCOJGAHQXU3YE`: an unsteered player horse is never turned by its velocity; while halted, holding the drive key must neither move the horse nor set `ridden = true` to spin on crowd push.
- `L-UKYQZ5SWCLH2U5RZ`: horse rear detection (`client/idle.pmr#step_track_horse`) uses battle time; verify the player's own horse rears cleanly even with drive key held.
- Reuse existing persisted `w.charge_phase[agent] = ChargePhase.Halted` and `w.charge_timer[agent]` where clean (check `core/save/battle.pmr` player-agent validation and `content_changed` handling so save/resume stays valid without breaking existing saves).
- Check wire protocol version / compatibility if adding a field to `header_code::AvatarState`.

### Origin
Promoted from backlog: B-TLVAT4YFSSOJ3UIO A player's own horse stands 0.9 s when stopped by a spear

### Why
When a spear stops a soldier's horse, the horse rears and stands for 0.9 s before riding on. A player's horse currently loses its speed but sets off immediately if the drive key is held, skipping the rear (and still snapping up to 114 degrees on crowd push in 2 of 25 staged key-held stops). The owner answered own-horse-stands: stand on drive-calls/2026-12-26g-spear-and-blow (2026-12-27): the same 0.9 s stand as a soldier's horse, while still letting the rider strike and guard.

### Done-when
- A player's horse stopped by a spear stands for 0.9 s even while the drive key is held, matching soldiers, and rears cleanly
- The rider can still strike and guard while the horse stands
- Client prediction and host agree on the halted stand window and the key-held crowd-push snap is gone

### Notes
Promoted from owner answer own-horse-stands: stand on drive-calls/2026-12-26g-spear-and-blow (2026-12-27) and replaces the key-held snap harvest note from U-UW6NPEEBB6R3ZIVY.


## Next
Ready to close `U-WDOQFFUJIEZZERGP` once final `STATE.md` is committed.

## Evidence
- Merged to `main` via `--no-ff` (`cc69ed8`, commits `1e65303`, `0146f6d`, `4cbc120`, `95b4eb1`):
  - **0.9 s stand with drive key held + clean rear:** `test_a_thrust_against_its_way_stops_a_player_horse` and `test_halted_player_horse_lead_aim_death_takeover_release_and_unmount` (`core/battle/sim_test.pmr`) prove exact 27-tick (`0.9 s`) `ChargePhase.Halted` stand at `vel == (0, 0)` under full drive + 3-angle crowd push, clean exit on tick 27 and acceleration on tick 28, and cleanup on death/`hand_over`/`release`/unmount `arm`/`retune`. `test_spear_stopped_player_horse_rears_cleanly_with_drive_key_held` (`client/avatar_test.pmr`) proves `peak_rears = 1.0` with `max_rear_u = 0.9833` (loopback) and `0.9167` (100 ms RTT), both `>= 0.88`.
  - **Strike and guard while standing:** `test_halted_player_horse_stands_strikes_guards_and_reconciles` (`core/net/room_test.pmr`) proves mid-stand guard (`Fate.Blocked`, 0 HP lost) and counter-strike (`Fate.Hit`) while remaining `Halted` for all 27 ticks.
  - **Client/host agreement & zero crowd-push snaps:** `AvatarState.halted_ticks` (`HAS_HALTED = 32`, `handshake::VERSION = 22`, Save v24 unchanged with halted player validation + zero-velocity check), `Predictor.step_halted` in `room::catch_up` for unretained inputs (`test_catch_up_consumes_halted_ticks_for_missing_inputs`), remote seat `passed()` silence recovery (`test_remote_seat_halted_horse_admit_judge_and_passed_stall`), and **25/25** staged key-held crowd-push spear stops with **0 heading snaps** (max halted delta `2.834° < 5°`, straight-ahead post-resume `0.0°`, pre-reconcile `pred.heading() == host_h` and `pred.halted_ticks() == host_halted`).
- **Independent `astra` review:** Round 1 (`REQUEST CHANGES`: 1 Medium `room::catch_up` missing-input stand ticks, 2 Low) -> Fix Round 1 (`95b4eb1`) -> Verification Pass 1: Medium and Low-1 resolved, only 1 Low RTT `pre_halted` test assertion left (harvested to `B-XGUWLXETLGSMFNRN`).
- **Verification gates on merged `main` (`cc69ed8`):** `mise run check` (522/522 passed), `mise run check:traps` (302/302 passed), `mise run net:hash` (1t/4t agree, bit-identical to baseline `0x9794cfeb499a165c`), `mise run save:resume` (300/300 × 4 byte-identical saves); plus `mise run smoke` passed on `95b4eb1` (identical code tree to `cc69ed8`).

## Harvest
- [x] learning: Live `world::retune` must clear derived mounted state to match save validation (`L-BFHCXQZ3IBDTTAUN`)
- [x] backlog: Player horse stand follow-ups: RTT `pre_halted` assertion (`astra` Low) and post-stand `body_turns_mps` acceleration heading snap observation (`B-XGUWLXETLGSMFNRN`)
