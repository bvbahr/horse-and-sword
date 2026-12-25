---
status: accepted
date: 2026-12-24
read_if:
  - you change how the tests are built or what the hook runs
  - a core test fails without a call chain, or only in CI
refs:
  - mise-tasks/check/static
  - mise-tasks/check/traps
---

# D-6PXUZMLTS7XXR3MN The hook runs core's tests optimised, and CI runs them again with the memory traps

## Context
Core's tests play whole battles one after another. In a debug build on a busy host the longest took 4.6 to 9.3 s of the 10 s a test may take, so a commit was refused now and then for a test that was right.

## Decision
The hook and `mise run check` run core's tests in an optimised build. CI also runs them in a debug build, whose runtime traps a use of freed or reset memory.

## Why
Asserts, overflow and bounds checks stay in an optimised build, and eleven faults put into the AI on purpose were caught by the same asserts in both. The battles run three to four times as fast, which is more than the 13 s of extra compiling: the longest test took 3.7 s at loads of 40 to 85, and the whole check 50 s in place of 66.

What an optimised build does not have is the traps. A pointer to memory already left had just passed a coder, a reviewer and a race checker unseen, so the traps are not given up; CI's machine is quiet, and the debug run costs it little.

Passed over: a shorter flank test (its last fact is seen at 62 of 65 s, and fewer soldiers would no longer be the battle we ship), a higher limit, and optimising the other packages' tests, which are too short to repay the compiling.

## Consequences
A use of dead memory in core shows after the push, not before the commit. A core test that fails in the hook prints no call chain; `mise run check:traps` gives it.
