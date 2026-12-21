---
phase: execute
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - While held, the avatar's guard follows the look between high and low, with a content deadzone (hysteresis around the aim threshold) so a small look does not switch it; the next blow's aim uses the same rule
  - A soldier raises its guard at the aim it reads from a foe's wind-up, holds it for a content time, then lowers it; a later read raises it again
  - Tests cover the deadzone and the soldier's guard dropping; net:hash, save:resume (if the hold needs saved state, it is saved and protocol/save bump), check and smoke pass
  - Kill pace on the co-op battle (3600 ticks) before and after is reported
---

# task/guard-feel

## Purpose
Guards behave as the owner settled: yours follows your look with a deadzone, soldiers' rise on the wind-up and drop after a while

## Scope
In: a content deadzone (aim_deadzone_deg) on the aim threshold, one rule (melee::aim_at with the aim held) for the guard held and the blow drawn back on the client; a soldier's guard lowered after a content hold (guard_hold_ms), with its time left saved per agent.
Out: a hold per troop kind (B-BRJRCT7LUADWGP3N); third-person aiming without the zoom's tilt and the see/read chance placeholders (B-Z3H55VK3ITTU6OMK keeps them); the lance in melee.json (t-horseman-lance).

## Context & constraints
The host takes a blow's and a guard's aim as an event from the client, never a pitch, so the client's choice of aim is the only place the deadzone applies; the host's own rule is the soldiers' hold, in sim::resolve's serial phase (a guard dropped in steer would race the foes reading it). New per-agent state, `guard_left`, is in the digest and the save (save version 10); no datagram says anything differently, so the protocol version stays.


## Next
Review; the owner judges the deadzone (2 degrees) and the hold (1.2 s) in play.
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Deadzone: test_a_look_within_the_deadzone_keeps_the_aim (core/battle/melee_test.pmr): 1.5 degrees either side of the threshold never flips the held aim over 40 wavers; past 2 degrees it changes. The client keeps `Driving.aimed` and asks aim_at once a frame for guard and blow alike.
- Soldier's guard: test_a_soldier_lowers_its_guard_after_the_hold (core/battle/sim_test.pmr): raised on a read, kept for the hold, lowered, raised again by a new read, a read during a hold restarts it, an avatar's never lowered.
- mise run check: 50 + 44 tests pass. smoke: exit 0. net:hash tick 1200: 0x2cbea4000ffcc95e at 1 and 4 threads (alive 5024). save:resume: 300 of 300 ticks equal and saves byte-equal at 1 and 4 threads.
- Kill pace, co-op 3600 ticks 1 thread: alive 1925 before, 1927 after. Hosted co-op (skip 1800, 1800 ticks): 1796 before, 1814 after.
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
- [ ] decision: a soldier lowers its guard after guard_hold_ms (one content value for all troops), in resolve's serial phase; the player's aim keeps its threshold within aim_deadzone_deg on the client
- [ ] backlog: a hold per troop kind with the brains (B-BRJRCT7LUADWGP3N), and the owner's judgement of the 2 degree deadzone and the 1.2 s hold in play
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
- 2026-12-21 deadzone and soldiers' guard hold built, measured, committed
