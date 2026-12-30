---
phase: finalize
owner:
  - BR; claude lead
created: 2026-12-30
success_criteria:
  - With CC unset, every mise task and dev script on Linux that builds through pomar uses clang; a CC that is set still wins
  - With gcc and with clang, the battle digests and the net hash are equal, and mise run check and check:traps pass with clang
  - A host without clang gets told what to install, and toolchain/apt-packages.txt names it, so GitHub's linux workflow passes with clang
  - The client's frame time and the build times are measured with both compilers on one machine, and the owner is told of anything that got slower
---

# task/clang-default

## Purpose
Linux builds the game with clang, whose battle ticks and frames are shorter than gcc's. The owner decided it on 2026-12-30.

## Scope
In: the C compiler of every Linux build through the tasks and dev scripts, the package list, and the player's package.
Out: macOS beyond the one flag its clang needs, and Windows, which builds with Microsoft's compiler. The gates on deb19 and rob1 with both compilers, which the owner did not wait for (backlog).

## Context & constraints
From B-MC2Y4ZLOB2TFQC4Q. The first figure was a side finding of the xc trial on deb38: about 13 % off the crush's median tick, there without link-time optimisation, because the trial's wrapper took that option out.

## Next
Settle what the independent review finds, land, watch GitHub's run, close.

## Evidence
All on gpc21, gcc 14.2.0 against clang 19.1.7 with the default's flags, 2026-12-30, at `7ba7516f` where no other commit is named.
- An independent review found that clang without `-fno-strict-aliasing` can return a stale value where gcc does not; reproduced, and `toolchain/aliasing_test.pmr` fails without the flag (L-444L2RPD7JH4X62J).
- Equal with both compilers: the digests of five sim checkpoints, a co-op battle at 1 and 4 threads, the net hash over 3,600 ticks, the last saves of the save/resume cases, and three of the client's screenshots.
- `check:traps`, `smoke` and `pack` pass. In the workflow's Debian container with the new package list and no gcc, `check:static`, `check:traps`, `smoke` and `net:udp` passed before the flags came in (at `9a556e0c`).
- Client's frame (`render_bench`, median of 7 runs in turn): p50 1.35 ms against gcc's 2.21 tiered, 6.67 against 9.01 at full detail; p99 2.46 against 3.60 and 10.81 against 12.75.
- Crush, two series of 7: p50 2.41 and 2.41 ms against 2.74 and 2.69 at one thread, 0.92 and 0.89 against 0.98 and 0.97 at four. Its p99 flipped between two levels for every compiler, so it says nothing.
- The aliasing flag costs 0 to 3 % of these medians, less than the runs differ.
- The review's second round found that a cast of NaN could give a number not equal to itself; `-fno-strict-float-cast-overflow` settles it (`957fcf32`). `toolchain/compiler-test.sh` holds both flags to a test that must fail without them. Medians of 7 runs in turn without and with that flag: frame 1.29 and 1.31 ms tiered, 6.52 and 6.59 at full detail; crush 2.33 and 2.33 at one thread, 0.87 and 0.89 at four; one digest in all 28 crush runs.
- Processor time of a release build of the client from an empty cache (median of 3): 82 s against 102.
- Landed as eb4755e6 after a full check on 9aaef9e7; GitHub's linux run 52666819982 passed on it, in a container without gcc from the package list.

## Harvest
- [x] decision: Linux builds with clang and the flags pomar's C needs (D-YQD4DYWOYACKOALJ)
- [x] learning: clang can miscompile pomar's C without a digest showing it (L-444L2RPD7JH4X62J)
- [x] learning: L-NMHVAKTBAQPTOWIM said that gcc stays; corrected
- [x] backlog: both gates with each compiler on deb19 and rob1 (B-44HPV7GLEJQLLRVF)
- [x] backlog: the compiler's version in the bench records (B-GQ5YQQ3M6X5EQBAK)
