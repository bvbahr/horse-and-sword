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
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
