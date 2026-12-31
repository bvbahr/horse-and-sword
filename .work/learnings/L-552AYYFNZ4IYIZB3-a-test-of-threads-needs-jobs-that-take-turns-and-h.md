---
date: 2026-12-31
read_if:
  - you write or change a test of work shared between threads
refs:
  - core/crew_test.pmr
---

# L-552AYYFNZ4IYIZB3 A test of threads needs jobs that take turns and helpers kept awake, or a piece done for the wrong round passes

## Observation
Two mistakes in how the crew hands over a job got through tests that ran it for thousands of rounds: the job read before the piece is claimed, and the claim made before the job is there. Every round's job lay in the same place on the stack, so a helper that held the last round's found this round's instead. With two jobs in an array that take turns, and the counts of both looked at, each mistake failed 40 runs of 40.

Looking at the counts after each round hid one of them again, in 16 runs of 20: the helpers fell asleep meanwhile, and only one still awake can be late. Looking after every eight rounds keeps them awake.

The posing's tests had a like gap: threads that all begin with the same wrong value agree with each other. They begin with rubbish now, another for each.

## Why it matters
Such a test passes for the wrong reason, and only breaking the code on purpose shows it.
