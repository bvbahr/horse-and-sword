---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - No test of the hook needs more than half its limit at a load of 50 on gpc21, or the one that does is no longer in the hook
  - What the shipped flank test proves of the AI is still proven
---

# task/the-shipped-flank-test-in-time

## Purpose
Every commit and every merge of the milestone waits on the hook. A test that fails because the host is busy stops good work and teaches whoever sees it to run the hook again without reading why.

## Scope
In: the longest tests of the hook, first `test_shipped_tactical_flank_launches_double_envelopment_and_screens` in core/battle/ai_test.pmr; how the hook runs them, if that is the cheaper way out.
Out: a higher limit, which only moves the day; the cost of the battle's tick.

## Context & constraints
- That test took 4.67 s at worst at a load under 38, and ran into the 10 s limit on 2026-12-24 at a load of about 30 with a save run and a bench beside it. It plays 65 s of a shipped scenario to show how that scenario goes.
- Next come the two on players without a soldier in core/net/room_test.pmr and the adaptive review in core/save/host_test.pmr, at 3 to 3.5 s.
- A cut battle loses what the long one proved by accident (L-B63T7K7IOOB47TIX).

### Origin
Promoted from backlog: B-QG5FPAOWZ6WP2KQH The shipped tactical flank test is the next to run into its time limit.

## Next
A worker builds it on the branch flank-test-in-time.

## Evidence

## Harvest
