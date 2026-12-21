---
phase: finalize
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
In: the strike button's cock and release; the front arc of every blow and of the guard; the stance (facing the camera and strafing at a stance pace on foot, a clamped torso turn mounted); facing and the cocked state in snapshots; protocol and save versions; the host's enforcement of the stance pace, the torso clamp and the facing of a blow.
Out: soldiers turning at a limited rate; contact hits (B-OWVAOEYG3K3XGGDS); a phalanx (B-DWOTJ6AUMZ7TTODA); attributes and skills (B-LAUSP74POXC4JWN3); retuning kill pace; art for the cocked pose beyond the poses the bodies task made.

## Context & constraints
Decision D-2TVDGNTQUKDEOZSP settles the numbers (300 ms wind-up, 200 ms release, 5 s hold, 120 degree arc, 0.8 stance pace, torso turn) and that soldiers keep defending by dice with one wind-up for all. Content holds values, code holds mechanisms: the melee values are in content/battle/melee.json (inside the battle digest), the host's judging trust in content/net/net.json. The host judges avatars' blows at the tick their player saw (D-FGZVB444O5T66XOK), and verdicts must reach the attacker's screen within 33 ms of the blade landing. The tick is 30 Hz; facing is an 8 bit code; net:hash and save:resume must stay bit exact at 1 and 4 threads.


## Next
Owner plays it: stance feel, the 0.8 pace, arcs and flanking, kill pace, the cocked pose and the mounted torso clamp.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Strike model: press draws back (Cock event, shown cocked to all), hold keeps it, release (Blow event with release stamp and face; the host knows the press from the Cock) swings; the host lands it at max(press + wind_up 300 ms, release + 200 ms) (`core/net/fight.pmr hear`); a cocked blow drops at `cock_hold_ms` 5000 and when a guard is raised, strike does nothing under a guard (`core/net/fighter.pmr`). Tests: `room_test test_a_blow_lands_at_the_later_of_its_wind_up_and_its_release`.
- Arcs: `melee::within_arc` (content `arc_deg` 120) gates soldiers' landing (`sim.pmr seek`), avatars' blows (`rewind::nearest_enemy`) and the guard (`sim::covering`, `fight::covers`). Test: `melee_test test_a_blow_reaches_only_the_front_arc`.
- Stance: client `avatar::Stance`, WASD relative to the camera while cocked/guarding/swinging, capped at content `stance_share` 0.8; mounted does not strafe and the sent facing follows the camera within content `torso_turn_deg` 60; others' avatars face their snapshot `face` while cocked, guarding or winding.
- Wire/save: snapshot gains a stance bit, then face (8 bits) and cocked (1 bit) when set; steers and blow events carry a face; protocol VERSION 8 -> 9, save VERSION 8 -> 9; the save keeps face (one byte), arc (soldiers), cocked per agent and the player's face and heading. Test: `save/battle_test` round trip of the new state.
- pomar check . --deny-warnings clean; pomar test core 41 passed, client 44 passed.
- net:hash tick 1200 0xc47beb1dadc456c0 -> 0x9cb2276918320d0c; 1 and 4 threads agree at ticks 300 (0xb0fd50e2300eeddf), 600 (0xebb2ffd1128e47fc) and 1200. Alive at 300/600/1200: before 5032/5032/5030, after 5032/5032/5024 (net:hash barely fights; kill pace is item 5 of the review round).
- Review round (host enforces the stance, 7 items):
  1. Host enforcement: `stance_share`, `torso_turn_deg` and `body_turns_mps` moved from content/render/controls.json to content/battle/melee.json (in the battle digest). `sim::steer_agent` caps an avatar on foot's drive to `stance_share` while it holds a blow drawn back or a guard up, and clamps a mounted avatar's face to its horse's velocity heading (`Player.heading`, saved) within `torso_turn_deg` (`melee::face_within`). The judge bounds a blow's face to the history's face at the release tick within `trust_deg` (content/net/net.json, 60), as it bounds position with `trust_m`. The client reads the same content for its prediction. Tests: `room_test test_an_avatars_blow_misses_what_is_behind_it`.
  2. Verdict budget (`mise run bench:melee`, 5 seeds pooled, 100 ms RTT, 20 ms jitter, 1 % loss): blade landing on the attacker's screen to the verdict in hand, p99 -45.3 ms for clicks (329 samples) and -29.5 ms for blows held 100 ms or more before release (409 samples), none over 33 ms; main measured -45.7 ms p99 (940 samples). The verdict comes before the blade lands. bench/net/melee_run.pmr now alternates clicks and held blows (held at least 100 ms), and reports them separately.
  3. The host takes the press from the Cock event it took (`Seat.press`, clamped to the rewind window), and a Blow with no Cock before it, one under a guard raised since, or held longer than `cock_hold_ms` is a miss. `held` is gone from the wire; a click says a Cock and a Blow. Test: `test_a_blow_not_drawn_back_or_held_too_long_is_a_miss`.
  4. The history keeps one facing byte per agent (`melee::face_of`), not two f32s; `world::Blow.arc_x/arc_y` and the avatar's `w.arc` writes were never read and are gone. Save of the save:resume run: 3538904 bytes -> 2410020 bytes (at tick 2715 2410012). The soldiers' `arc_x/arc_y` stay: a soldier's landing reads them.
  5. Kill pace over the co-op battle (`bench-battle --scenario coop --ticks 3600`, AI both sides, 1 thread): main 2441 alive of 5040, this branch 1925. As the host serves it (`--hosting coop --skip 1800 --ticks 1800`): main 2348 alive, this branch 1796. About 20 % more dead in the same time; see Harvest.
  6. Smoke: a held strike through a server is its own step, on a battle that cannot reach the avatar (t-strafe-rider-judge, U-6XDGYJ6ALVV4RT4X, has it). Tests added: soldier outside its arc (`sim_test test_a_soldier_strikes_only_within_its_front_arc`), a guard from behind or beside does not cover (`test_a_guard_covers_only_what_comes_from_its_front`), an avatar's blow behind it misses in the judge, a Blow with no Cock, under a guard or held too long is refused.
  7. content/render/card.json describes hold and release. `held` left the wire, so the wire carries no hold limit; `cock_hold_ms` is now refused below `wind_up_ms` at load.
  Also: the snapshot absolute form says a stance in one bit (face and cocked only when set); without it bench:net's far-blocks pace check went OVER by one block. bench:net after: upload per player mean 0.720 Mbit/s (main 0.720), worst second 0.985 (main 0.987), against 3.0; the one remaining OVER, orders p99 234 ms against 250, is on main too.
- mise run check and smoke pass (see t-strafe-rider-judge for the final runs) (render_gate_melee scenario strikes by click: press, then release next frame).
- save:resume: 1 and 4 threads, 300 of 300 ticks after the save at tick 2415 match the uninterrupted run; save 2410020 bytes (2410012 at tick 2715).
- Merged to main as 633d676 (2026-12-21) after an Opus review, one fix round, a verification and the split-out t-strafe-rider-judge's review ('ready to merge'). On merged main: mise run check (core 48, client 44 passed), smoke rc 0 (the strike step: 5 blows struck, 5 ruled), net:hash tick 1200 0x9cb2276918320d0c alive 5024 with 1 and 4 threads agreeing, save:resume 300/300 at 1 and 4 threads, saves at tick 2715 of 2410012 bytes. Log: gpc21:/scratch/agent2/horse-and-sword/U-GGWU2ML3XZ2VJDAA/merge-main.log.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: an avatar's blow arc is its facing at release (when the host learns of it), not at the press; the settled call says "when the wind-up began"
- [x] learning: the host enforces the stance pace, the torso clamp and the blow's facing (within `trust_deg` of the history's); a client cannot claim a facing behind it
- [x] backlog: other players do not see a mounted rider's torso turn, only the horse's heading
- [x] learning: the avatar's cooldown counts from the release, not the press
- [x] learning: snapshots carry a facing for player avatars only; soldiers' facing is derived from their target on each end
- [x] learning: other players see a cocked blow's aim from the press; a feint (guard raised after cocking) shows to others at once
- [x] backlog: reactive dodging is hard when soldiers' wind-up equals the avatar's 300 ms; check in play
- [x] backlog: kill pace rose about 20 % in the co-op battle (alive 2441 -> 1925 AI only, 2348 -> 1796 hosted): guards of soldiers cover only their front arc, and a soldier faces its own target, so a flank is not guarded; the owner may want a retune
- [x] backlog: soldiers turning at a limited rate (owner is asked); an avatar's blow arc is its facing at release
- [x] learning: net:hash barely fights (alive 5030 -> 5024), so kill pace is measured on bench:battle co-op

## Log
- 2026-12-20 initialized
- 2026-12-20 owner answered the strafe sheet; decision D-2TVDGNTQUKDEOZSP; backlog B-OWVAOEYG3K3XGGDS (contact hits), B-DWOTJ6AUMZ7TTODA (phalanx), B-LAUSP74POXC4JWN3 (attributes and skills)
- 2026-12-21 phase initialize → execute
- 2026-12-21 strafe stance built: strike cock/release, arcs, stance, facing in snapshots, versions 9; net:hash 0x9cb2276918320d0c, save:resume ok
- 2026-12-21 mise run check and smoke pass on 4f49019
- 2026-12-21 review round: host enforces the stance, Cock-based press, history face byte, smoke held strike, tests, melee bench held vs click
- 2026-12-21 owner answered drive-calls/2026-12-21b-strafe-arc: arc at release (decision amended), turn rate for everyone as its own task (backlog)
- 2026-12-21 rider's blow bound by the torso turn on the host, smoke strike made deterministic, Evidence corrected (t-strafe-rider-judge)
- 2026-12-21 merged 633d676; harvested: decision amended (arc at release), host-stance decision, net:hash learning, rider torso backlog, notes on B-ZBHFWXFHBX65QY5Z and B-ZCLN57EX2BBKZNUA
- 2026-12-21 phase execute → finalize
