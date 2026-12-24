---
phase: finalize
owner:
  - claude
created: 2026-12-24
success_criteria:
  - The hook's tests pass ten times in a row at a load of 50 on gpc21
  - 'What the test proves is still proven: each leg of the flank, the seat''s hand-over and the digest'
parent: U-YYHEYD4N4Z4PVPFX
---

# task/shorter-save-test

## Purpose
The commit hook stops refusing sound commits because one test needs nearly all of its time limit. It holds up every unit under M2.

## Scope
In: the longest test of core/save/host_test.pmr, and any other test of the hook that comes near its limit at a load of 50.
Out: the time limit itself, what the host saves, the battle.

## Context & constraints
- A test that is split must not play the same long battle once for each part, or the check as a whole gets slower.
- Raising the limit hides the next test that grows into it.
- Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-save-test.md.

### Origin
Promoted from backlog: B-PNLZ22B6IUFUO5KW The longest save test runs into its time limit on a loaded host and blocks commits

### Why
`test_host_save_restore_flank_legs_seat_handoff_and_digest_completeness` (core/save/host_test.pmr) needs about 9 s of its 10 s limit, so on this loaded host the commit hook refuses commits that have nothing to do with it: many times on 2026-12-24 alone, a few minutes each, for every worker. A hook that often fails for no reason teaches people to skip it.

### Done-when
- The hook's tests pass ten times in a row at a load of 50 on gpc21
- What the test proves is still proven: each leg of the flank, the seat's hand-over and the digest

### Notes
It holds several proofs in one body (2700 ticks of army_asymmetric beside every restored room, then the seat, then the digest): split it by proof, or start the battle nearer the legs.


## Next
Every criterion holds: finalize and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- On main as c4c8e3f, 2026-12-24: mise run check passed ten times in a row at a load of 31 to 50 (six of them between 39 and 50); the longest of the four new tests needed 2.0 s at most where the old one needed 8.5.
- Independent review: every assertion of the old test lives on in one of the four, and breaks of the restore on each leg, in the wait, at the seat's hand-over and in the digest are caught. It found one proof lost, a rider in the middle of clearing the wing; the save on that leg now waits until the rider is under way, and the same break fails the test at tick 31. Not caught any more: a restore that refuses a plan older than 1,700 ticks, a bound the code does not have.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
