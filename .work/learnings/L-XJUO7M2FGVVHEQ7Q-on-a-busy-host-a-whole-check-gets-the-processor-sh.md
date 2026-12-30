---
date: 2026-12-30
read_if:
  - a test runs into its time limit in a check and passes alone
  - you set a time limit for a test, or change how many suites a check runs at once
refs:
  - mise-tasks/check/tests
  - toolchain/parts.sh
---

# L-XJUO7M2FGVVHEQ7Q On a busy host a whole check gets the processor share of one session, so a test in it can take eight times as long as alone

## Observation
On 2026-12-30 four checks of the campaign's skills failed on gpc21, at loads of 70 to 125, without a wrong result from the game: other tests ran out of time each time, and raising the limit from 30 to 60 s only moved the failure to the next one. `test_wide_land_agrees_with_the_plain_sums` passed 60 s in a check and took 7.4 s alone, minutes later, at about the same load.

Linux groups processes by session when `/proc/sys/kernel/sched_autogroup_enabled` is 1, and gives every group the same share. A check starts all its suites and their compilers in one session, so they divide among themselves what any other single program there gets. A suite started by hand has that share alone. `/proc/<pid>/autogroup` shows which group a process is in.

## Why it matters
A limit in seconds of the clock says nothing about the test on such a host, and passing alone proves little about the check. The local limit is there to end a test that hangs; whether a test has become slow shows on GitHub, where the suites run one after the other. A smaller load of our own helps too: a check waits for its own compilers first.
