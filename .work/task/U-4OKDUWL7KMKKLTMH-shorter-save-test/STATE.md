---
phase: execute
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
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
A worker builds it on branch shorter-save-test; then a review and the merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
