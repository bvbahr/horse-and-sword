---
date: 2026-12-24
read_if:
  - you split or shorten a slow test
  - a test runs into its time limit
refs:
  - core/save/host_test.pmr
---

# L-B63T7K7IOOB47TIX The test runner plays tests one after another, and a shortened battle loses what it proved by accident

## Observation
The runner of pomar 0.1.2 plays a suite's tests one after another. Splitting the longest save test into four (U-4OKDUWL7KMKKLTMH, 2026-12-24) saved no time by itself: 8.5 s became 2 s for the longest part only because each flank battle was cut to half its soldiers and the riders strike sooner. The digest's 31 opened rooms took 0.05 s together; the ticks of the battle were nearly all of the cost, about 1.9 ms each at 1,480 soldiers.

The cut battle lost a proof that nobody had written down: at one save of the long battle a second rider group happened to be in the middle of clearing the wing. Only a break of the restore, tried on the old test and the new, showed it.

## Why it matters
The time limit is per test, so a split helps against the limit and not against the length of the check. When a long scenario in a test is cut, what it covered by accident goes with it: break the code in ways the old test catches and see that the new ones still do.
