---
phase: finalize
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
Both criteria hold: finalize and close.

## Evidence
- The bar, written before the change: 5.0 s for the longest test at a load of 50 or more. Ten full checks on each side, taking turns, at loads of 40 to 85: before, 6 of 10 had a test over 5 s, at worst 9.34; after, none, at worst 3.70. The tests of the flank and all others are as they were; only their build is optimised.
- Eleven faults put into the AI in a throwaway copy were caught by the same asserts, with the same values, in the debug and the optimised build.
- CI runs core's tests in a debug build for the memory traps an optimised one lacks: a test that reads an array after its arena was reset fails there and passes optimised. On the merged tree check passed (161, 106, 1, 1, 3) and check:traps passed (161).

## Harvest
