---
status: accepted
date: 2026-12-30
read_if:
  - you change what a commit, a push or landing on main checks
  - you change how the tests are built, or when they run
  - you skip a build or a test run because nothing changed
refs:
  - mise-tasks/check/_default
  - mise-tasks/check/tests
  - mise-tasks/check/traps
  - mise-tasks/land
  - toolchain/passed.sh
  - toolchain/release.sh
supersedes:
  - D-6PXUZMLTS7XXR3MN
---

# D-7DO6DI24HRMFYMX5 The tests run once for each version of the code, before it goes to main; a commit runs the quick checks

## Context
The hook ran every test suite, so a one-file commit on a busy host took over four minutes. Several agents commit from one machine, each commit held the shared checkout's index meanwhile, and the same code was tested again at every commit and merge. The owner asked on 2026-12-29 for the tests to stand before main only.

## Decision
A commit runs the quick checks alone. The tests run once for each version of the code, by `mise run check`, which records the pass; landing on main and pushing to it look that record up and refuse without it. On one host test runs queue. The release client and server, which people wait for to play, are built only when something that goes into them has changed.

Core's tests keep running optimised here and a second time in CI's debug build, whose runtime traps a use of freed memory.

## Why
What counts is that main holds tested code, and a branch may be broken between two commits. A version is the content of the tree without the records and docs, so a merge, a rebase or another worktree with the same code needs no second run. The pass is taken on a copy of the commit, since a checkout holds other people's edits and ignored files that hide a fault or are one.

Looking a pass up, not running the tests at the push: whoever pushes would wait minutes with main moving on under them. Queueing: two runs side by side end no sooner than one after the other, and tests go over their time limits.

Skipping builds is kept to the two programs that are played. What measures always builds, since a time must belong to the program just built, and debug builds take a fraction of a second.

Core optimised: its tests play whole battles, three to four times as fast that way, and asserts, overflow and bounds checks stay. Eleven faults put into the AI on purpose were caught in both builds. Only the memory traps are lost, and a pointer to dead memory had once passed a coder, a reviewer and a race checker, so CI keeps them.

## Consequences
A branch can hold commits that fail a test, and the fault shows only before landing. The records of passes are one host's: another host tests again. A push with `--no-verify`, or from a branch older than the hook, is not held back; GitHub's run on main is what tells then. A use of dead memory in core shows after the push, and `mise run check:traps` gives the call chain.
