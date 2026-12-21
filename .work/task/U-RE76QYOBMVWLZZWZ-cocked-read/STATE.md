---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - When an avatar lets go of a cocked blow, the foe it faces reads it afresh at the released aim, with the same dice, raising and restarting its guard hold; a test shows a blow held past guard_hold_ms meets a raised guard when read
  - 'Determinism, save and checks hold: check, smoke, net:hash at 1 and 4 threads, save:resume'
  - t-guard-feel's Evidence states kill pace correctly (fewer alive is more dead) and says why it rose
---

# task/cocked-read

## Purpose
A held blow cannot outwait a soldier's guard: the foe reads it again when it is let go

## Scope
In: a second read of an avatar's blow by the foe it faces (sim::foe_ahead) when the cocked blow is let go, at the released aim with the same dice; a room test for a blow held past guard_hold_ms.
Out: soldiers' blows (they never hold); the judge's victim choice; a deterministic bot that holds blows.

## Context & constraints
Split from t-guard-feel's verification, which found a held blow could outwait the 1.2 s guard hold set by the read at the press. The host's Cock and release in core/net/fight.pmr are where the reads happen; the hash and the save must stay deterministic. Built on t-guard-feel's branch.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commit 2c2ca74 (on t-guard-feel's branch, merged in 4e27bfd): the host's release in core/net/fight.pmr has the foe ahead read the blow again at the released aim with the same dice. test_a_foe_reads_a_cocked_blow_again_as_it_is_let_go (core/net/room_test.pmr): a guard raised at the press has run out after guard_hold_ms, and the release raises it anew with its hold restarted.
- On merged main 4e27bfd: check, smoke rc 0; net:hash tick 1200 0x657a9f6485ec381b at 1 and 4 threads (bots never hold, so unchanged by this fix); save:resume 300/300 with byte-equal 2430172-byte saves at 1 and 4 threads. Kill pace (alive of 5040): co-op 3600 ticks 1925 → 1855; hosted 1796 → 1796. t-guard-feel's Evidence states the kill pace as more dead and why. Opus review: ready to merge, 4 lows (backlogged in B-ZCLN57EX2BBKZNUA).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
