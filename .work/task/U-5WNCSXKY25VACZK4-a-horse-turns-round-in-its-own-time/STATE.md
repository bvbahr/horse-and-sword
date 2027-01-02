---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - In the counted battles no horse turns farther in one step than a bound set from how fast a horse can turn, but where it is set down anew
  - Riders reach and strike their foes as often as before, and a run or a ride takes at most a tenth longer
  - A player's own horse obeys the same bound, and the client shows it where the host has it
  - The test with a delayed connection in `core/net/room_test.pmr` also holds the client's halt to the host's, once the first stop has arrived
  - check, check:traps, net:hash, save:resume and smoke pass, and a Windows run
---

# task/a-horse-turns-round-in-its-own-time

## Purpose
Whoever watches or sits a slow horse sees it come round on its feet, where today it can face about within a single step as soon as it is pushed, or sets off, another way than it stands.

## Scope
In: how a horse's heading follows its way (`core/battle/melee.pmr#step` and its callers), for the riders the computer moves and for the player's, on the host and in the client's prediction.
Out: how hard a horse starts, brakes and gallops; what a push does to a body's place; where riders go; the rider's sway (B-LQ4XW53LBAZ7OGVL); the drawing of the legs.

## Context & constraints
- Above `body_turns_mps` (0.3 m/s) a horse faces the way it moves, at once. Below it, it turns at `mounted_pivot_deg_s` (85 degrees a second). A courser gains 0.333 m/s in one step of a thirtieth of a second, so one step is enough to cross over.
- A player's horse whose player holds no key is never turned by its velocity (D-E22YCOJGAHQXU3YE). The computer's riders have no such rule: a push turns their horses.
- The host and the client's prediction step the same function and have to stay the same to the bit. The heading is saved, is on the wire and turns the arcs of the rider's blows and guard.
- How a player's horse feels is the owner's: the bound stays above what a player rides on purpose, and what is left to taste goes on a sheet.

### Origin
Promoted from backlog: B-XGUWLXETLGSMFNRN Player horse stand follow-ups: RTT pre_halted assertion and post-stand body_turns_mps snap, and the line on a pushed horse in B-6MMXGWCM22E2MNNM.

## Next
A designer counts how often and when horses face about, and tries a mend; a coder builds it after that.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
