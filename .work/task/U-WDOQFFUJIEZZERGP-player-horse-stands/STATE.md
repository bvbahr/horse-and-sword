---
phase: execute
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
Launch Slot 2 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/player-horse-stands` to implement the 0.9 s player horse stand across sim, save validation, net header/prediction, and tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
