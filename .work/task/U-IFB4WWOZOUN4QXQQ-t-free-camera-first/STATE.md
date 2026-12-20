---
phase: finalize
parent: U-YJ6CNRIV5QN6V5WU
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A fallen player is in the free camera with no soldier taken until they press the take-soldier key, which is F4 in content; pressing it takes the nearest standing foot soldier of theirs (no sooner than take_over_s after the fall), and pressing it while steering one gives it back and flies again
  - The prompt after a fall names F4 and, while the player flies, the cooldown before a soldier can be taken, worded as the owner chose on drive-calls/2026-12-20p-free-camera; the controls card names the key; the words are content
  - smoke's spectate run takes a soldier by the key and gives it back, and net:hash and save:resume still pass (save layout 7)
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


## Evidence
- Design: the stance is host state. The client says in handshake::Join whether its player flies after a fall (it always does); restart_seat seeds the seat's stance from it, except for a seat that steers a living soldier it took over, whose accept says so (Accept.holds) and which is seeded as it was, not flying, so the rejoiner keeps the soldier until F4 gives it back; the client then starts as one who has fallen (avatar.fallen) with the stance CALM. room.advance_by keeps a flying seat watching from the tick its agent, an avatar or a soldier, is first seen fallen, with no client message, unless the player has chosen since the last tick it stood (Inputs.stood). Seats with no player, bench bots and the room tests' seats say they do not fly and take a soldier as before. The client flies its own camera when its avatar or steered soldier falls and says watching when flying or before any fall. Protocol 6 to 7 (join gains a byte, accept gains a byte), save 6 to 7.
- Latest run, on the result of merging main (86a0498) into the branch, gpc21 (shared, llvmpipe), log /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/evidence3.log: mise run check (35 + 17 tests; new: flies-after-a-fall by asking only, back on a soldier keeps it until F4 gives it up and a choice at the fall is not overwritten), smoke, net:hash, save:resume all rc 0. net:hash unchanged, 0x7c60637af4c8a0b1 at tick 1200 (1 and 4 threads agree); save:resume 300 of 300 ticks at 1 and 4 threads. The save grew 64 bytes (1964200 to 1964264): two fields per seat, the flies flag and `stood`, each 4 bytes in the save's encoding, over 8 seats; 32 of them came in the first round and 32 now.
- render_gate_spectate judges (scripted runs): SoldierUnasked, CameraSlow (0.5 s), SoldierNeverGivenUp, SoldierNeverTaken, SoldierFellFirst, SoldierNotReleased, SoldierKept. Run passes: avatar falls, camera flies, F4 at 5.5 s, soldier 26 at 7.8 s, F4 at 9.0 s, avatar back at 9.7 s.
- Criterion 2: the owner kept the count and gave the wording (drive-calls/2026-12-20p-free-camera, countdown: keep-count, "F4: take control of the next soldier (cooldown: N seconds)"). prompt.json now says "{key}: take control of the next soldier (cooldown: {seconds} s)" while flying, the same without the cooldown once it has run, and "{key}: fly the camera instead (soldier in: {seconds} s)" / "(taking a soldier)" while a soldier is coming. The point key moved from Left Alt to F3 (owner, alt-f4), so Alt+F4 no longer closes the window. mise run check (35 + 17) and smoke pass on gpc21, log /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/smoke-words.log.
- Decision D-V5EETXPLO65INUOS supersedes D-RB4TO5AOHJ4AFRBW; sim.pmr's relieve comment and prompt.pmr's citation updated.
- Merged to main as a9de079 on top of the owner's building-grammar merge (6258b3b; one conflict in client/main.pmr, both sides kept). On the merged result, gpc21: mise run check (35 + 19 tests), smoke, net:hash (0x7c60637af4c8a0b1 at tick 1200, unchanged) and save:resume (300 of 300 ticks at 1 and 4 threads, 1964264 bytes) all rc 0; log /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/merge-main.log.

## Harvest
- [x] backlog (B-KBSYFEC2L6W2KL2I): the prompt's falling_due line ("a soldier is being taken") and flying_due promise a soldier even when the seat has none standing; the host looks again each tick, so the line should say so or wait (needs the host's word, not the client's count)
- [x] backlog (owner): answered, the point key is F3 now; Alt (the point key) + F4 closes the window on most desktops; pick another point key or another take key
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
- 2026-12-20 fix round: stance seeded at join and kept by the host (protocol 7, save 7), flying line reworded (it still counts the seconds before asking is answered), spectate run judges the fly and the unasked take, decision recorded
- 2026-12-20 rejoin round: accept says whether the seat holds a soldier, a choice made at the fall is kept, main merged
- 2026-12-20 owner's words: the cooldown line as they worded it, the point key on F3
- 2026-12-20 phase execute → finalize
- 2026-12-20 merged a9de079; the last verification's lows are B-FU5PM3XYYD3QW4UZ
