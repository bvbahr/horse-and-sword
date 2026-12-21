---
phase: finalize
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
In: a content deadzone (aim_deadzone_deg) on the aim threshold, one rule (melee::aim_at with the aim held) for the guard held and the blow drawn back on the client; soldiers' guards read the wind-up as it begins (the foe of a soldier's blow in resolve's serial phase, the foe an avatar faces when the host takes its Cock and again when it takes the release, each read afresh) and are raised before the blow lands, held for a content time (guard_hold_ms) and lowered, with the time left saved per agent; the landing meets the guard then held, with no second read.
Out: a hold per troop kind (B-BRJRCT7LUADWGP3N); third-person aiming without the zoom's tilt and the see/read chance placeholders (B-Z3H55VK3ITTU6OMK keeps them); the lance in melee.json (t-horseman-lance).

## Context & constraints
Several foes winding up at one soldier: the guard stands at the aim of the last read in agent order. An avatar's cocked blow is read at the press at the aim cocked; a blow let go at another aim is the feint, and the guard stays at the read aim. A save's guard_left is clamped to the content's hold on restore. The host takes a blow's and a guard's aim as an event from the client, never a pitch, so the client's choice of aim is the only place the deadzone applies; the host's own rule is the soldiers' hold, in sim::resolve's serial phase (a guard dropped in steer would race the foes reading it). New per-agent state, `guard_left`, is in the digest and the save (save version 10); no datagram says anything differently, so the protocol version stays.


## Next
Review; the owner judges the deadzone (2 degrees) and the hold (1.2 s) in play.
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Deadzone: test_a_look_within_the_deadzone_keeps_the_aim (core/battle/melee_test.pmr): 1.5 degrees either side of the threshold never flips the held aim over 40 wavers; past 2 degrees it changes. The client keeps `Driving.aimed` and asks aim_at once a frame for guard and blow alike.
- Early raise: test_a_soldier_raises_its_guard_as_the_foe_winds_up (core/battle/sim_test.pmr): on the tick a soldier's wind-up begins, its foe's guard is up with its hold running, before the landing.
- Hold: test_a_soldier_lowers_its_guard_after_the_hold: kept for the hold, lowered, raised again by a new read, a read during a hold restarts it, an avatar's never lowered.
- Cocked blow read afresh (done under t-cocked-read): test_a_foe_reads_a_cocked_blow_again_as_it_is_let_go (core/net/room_test.pmr): a foe's guard raised at the press has run out after guard_hold_ms, and the release raises it anew with its hold restarted.
- mise run check: 52 + 53 tests pass. smoke: exit 0. net:hash tick 1200: 0x657a9f6485ec381b at 1 and 4 threads (alive 5022; 5024 with the read at the landing). save:resume: 300 of 300 ticks equal and saves byte-equal (2430172 bytes) at 1 and 4 threads.
- Kill pace against main f1c9178 (alive of 5040; fewer alive is more dead): co-op 3600 ticks 1 thread 1925 before, 1855 after, which is 70 more killed (about 4% more of the 3115 dead); hosted co-op (skip 1800, 1800 ticks) 1796 before, 1796 after. Why more die: a read now sets the guard about 9 ticks before landing, so in a crush another foe's later read at the other aim overwrites it (last read wins) and the first blow meets the wrong guard; and guards being up more often lets attackers' see roll find the open aim.
- Merged in 4e27bfd and pushed; the four checks on merged main pass with the numbers above.

## Harvest
- [x] decision: a soldier lowers its guard after guard_hold_ms (one content value for all troops), in resolve's serial phase; the player's aim keeps its threshold within aim_deadzone_deg on the client
- [x] backlog: a hold per troop kind with the brains (B-BRJRCT7LUADWGP3N), and the owner's judgement of the 2 degree deadzone and the 1.2 s hold in play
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
