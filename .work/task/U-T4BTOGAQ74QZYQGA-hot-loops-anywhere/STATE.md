---
phase: execute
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
A sonnet subagent measures the flag with and without the other beside it, and puts in the simpler of what wins. Then an independent review, and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
