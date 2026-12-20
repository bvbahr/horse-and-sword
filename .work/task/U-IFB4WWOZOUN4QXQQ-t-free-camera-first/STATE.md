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
In: the host's default stance after a fall (fly, not take); the take/leave key bound to F4 in controls.json; prompt.json lines; card naming; the spectate smoke run and render_gate_spectate timings
Out: choosing which soldier (pick-soldier, later); changing take_over_s; free camera controls

## Context & constraints
t-fall-prompt (closed, 8ad398f) added the prompt; s-spectate's take-over and Tab toggle are in main (D-RB4TO5AOHJ4AFRBW: a fallen avatar keeps ordering, then takes over a soldier). The owner: 'free-camera-first', comment 'But let's make it F4 to gain control'. The owner confirmed (2026-12-20): F4 toggles both ways, taking a soldier and giving it back; Tab no longer does. Protocol/save version 6: bump only if the wire or save changes.


## Next
Ready for review and merge.

## Evidence
- Change is client-side only: the key is content (controls.json free_camera = F4), the client flies the camera in the frame after the avatar or a steered soldier falls (client/main.pmr) and tells the host watching, so the host's unchanged take-over (watching false, no sooner than take_over_s) happens only on F4; F4 while steering a soldier gives it back. No wire or save change: protocol and save stay at 6; host default stance untouched.
- mise run check, smoke, net:hash (1 and 4 threads agree, hash 0x7c60637af4c8a0b1 at tick 1200, as before), save:resume (300 of 300 ticks, 1 and 4 threads): all rc 0; log /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/evidence.log (gpc21, shared, llvmpipe).
- render_gate_spectate: the avatar falls near 3.8 s, the camera flies, the scripted F4 at 5.5 s takes the soldier (agent 26 at 7.8 s, take_over_s after the fall), F4 at 9.0 s gives it back (avatar agent 0 at 9.2 s); the run judges SoldierNeverTaken/FellFirst/NotReleased.
- Shots in /scratch/agent2/horse-and-sword/U-IFB4WWOZOUN4QXQQ/shots/: 4.5 s prompt after the fall (flying, countdown), 6.0 s (asked, soldier comes in 2 s), 9.0 s steering the soldier (no prompt).

## Harvest
- [ ] backlog: the take is requested by the client's stance; with take_over_s near 0 the host could take before the client's fly stance arrives (one snapshot round trip). Fine at 4 s; a host-side default of watching would close it but changes hashes.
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
