---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - A test lets a player's blow land after its player has taken over a soldier, and the host judges it without a panic
  - A test lands two felling blows on one agent in one tick, and the first one's kind and direction stay its kill
  - A test strikes the avatar of a player gone silent, and the blow is judged once hold_ms has passed
  - The test of a way the weapon does not offer may step the battle without a panic of its own making
---

# task/blows-that-outlive-their-striker

## Purpose
A blow is judged after it is let go, and by then its striker may have fallen, taken over a soldier or gone silent. One such case once panicked the host, which ends the battle for every player on the LAN. No test holds them.

## Scope
In: tests of the host's judging of blows and of the kill the sim keeps; mends of what they find.

Out: new rules, the client.

## Context & constraints
- Few tests, only where a silent break is costly: D-D4FZG3W2Q7WUFBOS. These three qualify: a panic ends everyone's session, every client draws the kill from what the sim keeps, and a blow at a silent player would be lost or land at once without anyone seeing why.
- The branch fluid-formations, which waits for the owner, changes core/net/room_test.pmr and core/battle; keep the changes there small.

### Origin
Promoted from backlog: B-XWXSEDBSHOOZEP64 Melee regression tests: a pending blow across a take-over, and a sturdier unoffered-aim room test, with B-2J4DULIDTPJIUWL7 Test that the blow that fells an agent stays its kill and the second half of B-FLYSVD3V4VUADDBX.

### Notes
- `judge_blows` in core/net/fight.pmr and `Pending.striker`: a room test with a short `take_over_ticks` would reach it.
- `land` in core/battle/sim.pmr keeps the first felling blow; the save and snapshot tests set the kill by hand.
- room_test's silence test never strikes the silent avatar.
- room_test's test of an unoffered way sets the weapon's `offers` for it to -1 and leaves the count `offered`, so a step of the sim would reach the panic of `pick`.

## Next
A coder works on the branch melee-tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, branch melee-tests at 6b85bf6: three new tests and the repaired one pass in mise run check, 0.3 s more. Each fails with the line it holds broken; the first with the old fault put back (the striker no longer compared), which today gives a wrong hit and no panic, since a blow keeps the weapon it was struck with. No fault was found to mend. The lead read the diff.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
