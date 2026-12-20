---
phase: execute
parent: U-YJ6CNRIV5QN6V5WU
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A fallen player is in the free camera with no soldier taken until they press the take-soldier key, which is F4 in content; pressing it takes the nearest standing foot soldier of theirs (no sooner than take_over_s after the fall), and pressing it while steering one gives it back and flies again
  - The prompt after a fall names F4 and no countdown while nothing is pending; the controls card names the key; the words are content
  - smoke's spectate run takes a soldier by the key and gives it back, and net:hash and save:resume still pass (the stance is saved as before)
---

# task/t-free-camera-first

## Purpose
After the avatar falls the player flies the free camera at once, and takes a soldier only when they press F4, as the owner chose on drive-calls/2026-12-20l-fall-prompt

## Scope
In: the stance after a fall (fly, not take), held by the host from the client's word at its join (protocol 7, save 7); the take/leave key bound to F4 in controls.json; prompt.json lines; card naming; the spectate smoke run and render_gate_spectate timings and what it judges; the decision superseding D-RB4TO5AOHJ4AFRBW
Out: choosing which soldier (pick-soldier, later); changing take_over_s; free camera controls

## Context & constraints
t-fall-prompt (closed, 8ad398f) added the prompt; s-spectate's take-over and Tab toggle are in main (D-RB4TO5AOHJ4AFRBW: a fallen avatar keeps ordering, then takes over a soldier). The owner: 'free-camera-first', comment 'But let's make it F4 to gain control'. The owner confirmed (2026-12-20): F4 toggles both ways, taking a soldier and giving it back; Tab no longer does. Protocol/save were 6; both go to 7 (the join says whether the player flies, the seat's inputs keep it).


## Next
Fix round done; ready for review and merge.

## Evidence
- Fix round after review of 81bf0f4. The stance is host state: the client says in handshake::Join whether its player flies after a fall (a client always does); restart_seat seeds the seat's stance from it; room.advance_by keeps such a seat watching from the tick its agent, an avatar or a soldier, is first seen fallen, with no client message needed. Seats with no player, bench bots and the room tests' seats say they do not (Inputs.flies false) and take a soldier as before. The client still flies its camera when its avatar or steered soldier falls (its own camera, and its stance word stays consistent), and says watching when flying or before any fall. Protocol 6 to 7 (join gains a byte); save 6 to 7 (Inputs keep the flag, 1 byte more per seat).
- mise run check (34 + 11 tests, new: a player who flies after a fall takes a soldier only by asking, including a rejoin after the delay and a soldier's fall), smoke, net:hash, save:resume all rc 0 (gpc21, shared, llvmpipe). net:hash: hash unchanged, 0x7c60637af4c8a0b1 at tick 1200 (and tick 300/600 as before), 1 and 4 threads agree; save:resume 300 of 300 ticks at 1 and 4 threads, the save 4 bytes larger (1964232 vs 1964200). Log /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/evidence2.log.
- render_gate_spectate now judges (not played runs): SoldierUnasked (a soldier before the first F4), CameraSlow (camera not flying within 0.5 s of an avatar's or soldier's fall), SoldierNeverGivenUp (two F4 asks but the soldier was never given up), plus the existing SoldierNeverTaken, SoldierFellFirst, SoldierNotReleased and SoldierKept. Run: avatar falls, camera flies, F4 at 5.5 s, soldier 26 at 8.2 s, F4 at 9.0 s, avatar back at 9.8 s; all pass.
- The prompt's flying line no longer counts a take-over: "F4: take a soldier, no sooner than N s from now", then "F4: take a soldier, at once" when F4 would answer now; the seconds are when asking can first be answered (owner asked for them), not a soldier coming. Shots in /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/shots/ (viewed shot-4.5s).
- Decision D-V5EETXPLO65INUOS supersedes D-RB4TO5AOHJ4AFRBW; sim.pmr's relieve comment and prompt.pmr's citation updated.

## Harvest
- [ ] backlog: the prompt's falling_due line ("a soldier is being taken") and flying_due promise a soldier even when the seat has none standing; the host looks again each tick, so the line should say so or wait (needs the host's word, not the client's count)
- [ ] backlog (owner): Alt (the point key) + F4 closes the window on most desktops; pick another point key or another take key
- [ ] backlog: a client rejoining a seat that holds a soldier is seeded as flying, so the host gives that soldier back to the AI; the join could say what the client holds
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 free camera first: F4 key, auto-fly on a fall, prompt and card words, spectate scenario presses
- 2026-12-20 fix round: stance seeded at join and kept by the host (protocol 7, save 7), flying line without a countdown, spectate run judges the fly and the unasked take, decision recorded
