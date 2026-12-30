---
phase: execute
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
Out: macOS, whose cc is clang, and Windows, which builds with Microsoft's compiler. The gates on deb19 and rob1 with both compilers, which the owner did not wait for (backlog).

## Context & constraints
From B-MC2Y4ZLOB2TFQC4Q. The first figure was a side finding of the xc trial on deb38: about 13 % off the crush's median tick, there without link-time optimisation, because the trial's wrapper took that option out.

## Next
Settle what the independent review finds, land, watch GitHub's run, close.

## Evidence
All on gpc21, gcc 14.2.0 against clang 19.1.7, 2026-12-30, at `768b7fce` where no other commit is named.
- Equal with both compilers: the digests of five sim checkpoints, a co-op battle at 1 and 4 threads, the net hash over 3,600 ticks, and the client's screenshots bit for bit.
- `check`, `check:traps`, `smoke`, `save:resume`, `net:hash` and `net:udp` pass with clang. In the workflow's Debian container with the new package list and no gcc, `check:static`, `check:traps`, `smoke` and `net:udp` pass (at `9a556e0c`), and so does `pack`.
- Client's frame (`render_bench`, median of 7 runs, load 2 to 14): p50 1.36 ms against gcc's 2.18 tiered, 6.64 against 9.04 at full detail. p99 2.38 against 3.53 and 10.58 against 12.75, where the ranges of the runs overlap.
- Crush (median of 7, load 14 to 29): p50 2.34 ms against 2.68 at one thread, 0.89 against 0.97 at four, where the ranges overlap a little.
- Release builds from an empty cache, processor time (median of 3): client 82 s against 100, server 36 against 47, core's tests with their run 197 against 315. Wall time favoured clang too, but the load fell during the runs.
- Nothing measured got slower.

## Harvest
- [ ] decision: Linux builds with clang, and a host without it stops
- [ ] learning: clang keeps every library it is given, where Debian's gcc drops the unused ones
- [ ] learning: L-NMHVAKTBAQPTOWIM says that gcc stays
- [ ] backlog: both gates with each compiler on deb19 and rob1
- [ ] backlog: the compiler's version in the bench records
