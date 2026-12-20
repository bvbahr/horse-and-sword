---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - While a blow is cocked or the guard held, the avatar faces the view's yaw, and WASD moves it forward, back and sideways relative to that facing; otherwise it turns to where it walks, as now
  - Strike draws back on press, stays cocked while held (dropped after 5 s, or by raising the guard), and swings on release, landing at the later of 300 ms after the press and 200 ms after the release, at the aim held at release
  - Every blow, avatars' and soldiers', hits only within its striker's 120-degree front arc as it faced when its wind-up began, and a raised guard stops only blows from that arc (content values)
  - While cocked or guarding a footman moves at 0.8 of a run (its own content value); mounted, the horse turns to where it goes and the rider's arc follows the camera only within a clamped torso turn
  - Other players see a strafing avatar face where it aims
  - check, smoke, net:hash and save:resume pass; protocol and save versions move if the wire or save changes
  - The owner plays it
---

# task/strafe-stance

## Purpose
From the owner's playtest (2026-12-20): while a blow is cocked or the guard is up, the avatar faces where the player aims and WASD strafes, so a player can dodge while attacking as well as block.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Owner plays it: stance feel, the 0.8 pace, arcs and flanking, kill pace, the cocked pose and the mounted torso clamp.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Strike model: press draws back (Cock event, shown cocked to all), hold keeps it, release (Blow event with held ticks, release stamp, face) swings; the host lands it at max(press + wind_up 300 ms, release + 200 ms) (`core/net/fight.pmr hear`); a cocked blow drops at `cock_hold_ms` 5000 and when a guard is raised, strike does nothing under a guard (`core/net/fighter.pmr`). Tests: `room_test test_a_blow_lands_at_the_later_of_its_wind_up_and_its_release`.
- Arcs: `melee::within_arc` (content `arc_deg` 120) gates soldiers' landing (`sim.pmr seek`), avatars' blows (`rewind::nearest_enemy`) and the guard (`sim::covering`, `fight::covers`). Test: `melee_test test_a_blow_reaches_only_the_front_arc`.
- Stance: client `avatar::Stance`, WASD relative to the camera while cocked/guarding/swinging, capped at content `stance_share` 0.8; mounted does not strafe and the sent facing follows the camera within content `torso_turn_deg` 60; others' avatars face their snapshot `face` while cocked, guarding or winding.
- Wire/save: snapshot gains face (8 bits) and cocked (1 bit); steers and blow events carry a face; protocol VERSION 8 -> 9, save VERSION 8 -> 9; the save keeps face, arc, cocked per agent and the player's face. Test: `save/battle_test` round trip of the new state.
- pomar check . --deny-warnings clean; pomar test core 41 passed, client 44 passed.
- net:hash tick 1200 0xc47beb1dadc456c0 -> 0x9cb2276918320d0c; 1 and 4 threads agree at ticks 300 (0xb0fd50e2300eeddf), 600 (0xebb2ffd1128e47fc) and 1200. Alive at 300/600/1200: before 5032/5032/5030, after 5032/5032/5024 (kill pace not visibly changed).
- mise run check passes; mise run smoke passes (render_gate_melee scenario strikes by click: press, then release next frame; the joined smoke client strikes nothing, 15 blows at its avatar).
- save:resume: 1 and 4 threads, 300 of 300 ticks after the save at tick 2415 match the uninterrupted run; save 3538904 bytes (3538892 at tick 2715).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: an avatar's blow arc is its facing at release (when the host learns of it), not at the press; the settled call says "when the wind-up began"
- [ ] learning: the torso clamp and the stance pace are enforced by the client only; the host trusts the steer and face it is sent (as it trusts steer length today)
- [ ] backlog: other players do not see a mounted rider's torso turn, only the horse's heading
- [ ] learning: the avatar's cooldown counts from the release, not the press
- [ ] learning: snapshots carry a facing for player avatars only; soldiers' facing is derived from their target on each end
- [ ] learning: other players see a cocked blow's aim from the press; a feint (guard raised after cocking) shows to others at once
- [ ] backlog: reactive dodging is hard when soldiers' wind-up equals the avatar's 300 ms; check in play
- [ ] backlog: re-tune kill pace if play shows it moved (net:hash alive 5030 -> 5024 at tick 1200)

## Log
- 2026-12-20 initialized
- 2026-12-20 owner answered the strafe sheet; decision D-2TVDGNTQUKDEOZSP; backlog B-OWVAOEYG3K3XGGDS (contact hits), B-DWOTJ6AUMZ7TTODA (phalanx), B-LAUSP74POXC4JWN3 (attributes and skills)
- 2026-12-21 phase initialize → execute
- 2026-12-21 strafe stance built: strike cock/release, arcs, stance, facing in snapshots, versions 9; net:hash 0x9cb2276918320d0c, save:resume ok
- 2026-12-21 mise run check and smoke pass on 4f49019
