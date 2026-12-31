---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - Release builds for x86-64 use clang's `-mbranches-within-32B-boundaries`, or a measurement says why not.
  - The battle, the client and a second processor were measured with and without it.
---

# task/hot-loops-anywhere

## Purpose
A battle's tick is up to a tenth dearer or not by where the linker happens to put one loop, so every change to the game can slow it for no reason of its own, and hide what it really costs. Processors of Intel's Skylake family do that, which both gate hosts have and many players will.

## Scope
In: clang's flag against it in the one place that names the compiler for Linux; whether it needs `-falign-functions=64` beside it; the battle, the client, and a processor of another family with and without it.
Out: Windows, whose compiler has a flag of its own (`/QIntel-jcc-erratum`), and macOS; any change to the game's code.

## Context & constraints
- `toolchain/env.sh` names the compiler and its flags (D-YQD4DYWOYACKOALJ); clang refuses the flag for other processors than x86.
- deb38.lan, deb19.lan (the gate's battle) and rob1.lan (the gate's client) are all of the Skylake family; gpc21 is not (Rocket Lake) and stands for everybody who has nothing to win.
- Taken only if the crush on one thread is 0.15 ms or more quicker on deb38.lan, no bench on any of the hosts is slower by more than 1 % at the median, and every digest stays. Both written down on 2026-12-31, before the runs.

### Origin
Promoted from backlog: B-AOJRXZKHPYX5OO5V Keep the battle's hot loops quick wherever the linker puts them

### Notes
In 4 to 5 runs each on deb38.lan the flag was quicker than even the lucky place: crush with 1 thread 3.03 ms a tick against 3.12, with 4 threads 1.19 against 1.29, co-op 1.71 against 1.79, for 1.8 % more code.

On main `7fece2bd` (deb38.lan, 1 thread, medians of 5), with `-falign-functions=64` and this flag, the crush goes from 3.37 to 3.04 ms a tick and co-op from 1.32 to 1.20, the digests the same. `-falign-functions=64` alone makes every build equally slow (2.23 against 2.01 ms with both, on `60b21c75`), so this flag is the one that wins.

## Next
Nothing: the measurement says why not, and both criteria are met.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
A tick at p50 / p99, ms; one commit built as main builds it, with the flag, and with `-falign-functions=64` beside it:

| | main | flag | both |
|---|---|---|---|
| deb38.lan, crush, 1 thread | 3.38 / 3.94 | 3.03 / 3.51 | 3.01 / 3.49 |
| deb38.lan, crush, 4 threads | 1.34 / 1.55 | 1.21 / 1.44 | 1.20 / 1.36 |
| deb38.lan, co-op, 1 thread | 1.33 / 2.02 | 1.19 / 1.84 | 1.21 / 1.83 |
| gpc21, crush, 1 thread | 2.40 / 3.29 | 2.40 / 3.20 | 2.43 / 3.05 |
| gpc21, co-op, 1 thread | 0.81 / 1.42 | **0.85** / 1.85 | 0.84 / 1.79 |

- **The bound that broke:** co-op on gpc21, slower by 2.9 % or more in nine rounds of ten, about 4 % at the median, where 1 % was allowed. Seven of the rounds ran at a load of 3 to 4. A confirmation with a control was planned and never ran, since the machine did not get quiet.
- **The client's processor time on rob1.lan**, main to flag: tiered 2.00 to 1.98, crush 5.64 to 5.56, follow 5.13 to 5.18 ms (0.97 %, where main against itself gives 0.9 %).
- The digests are the same; the client grows by 1.3 % and the server by 1.8 %; a build takes as long.
- The flag and its test are in `01ffee18`, taken back by `6c2eeee7`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: Linux builds do not use the flag
- [x] backlog: bench:gate --compare builds both checkouts with one compiler
