---
phase: execute
owner:
  - BR; claude lead
created: 2026-12-30
success_criteria:
  - The sim gate and the frame gate have run with both compilers on their own machines, with equal hashes, and gcc or clang is chosen from that.
  - With CC unset, every mise task and dev script on Linux that builds through pomar uses clang; a CC that is set still wins
  - With gcc and with clang, the battle digests and the net hash are equal, and mise run check and check:traps pass with clang
  - A host without clang gets told what to install, and toolchain/apt-packages.txt names it, so GitHub's linux workflow passes with clang
  - The client's frame time and the build times are measured with both compilers on one machine, and the owner is told of anything that got slower
---

# task/clang-default

## Purpose
TODO: why this unit exists, in one or two sentences.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-MC2Y4ZLOB2TFQC4Q See whether release builds should use clang, which made the battle tick about 13 % shorter than gcc

### Why
A shorter tick is room for more soldiers and smaller servers, and this one would cost no change to the game's code. pomar takes the compiler as an option (`--cc`).

### Done-when
- The sim gate and the frame gate have run with both compilers on their own machines, with equal hashes, and gcc or clang is chosen from that.

### Notes
On deb38 (i5-8500, idle), at main `0f24574d` with pomar 0.2.0, crush, 300 ticks, three alternating runs each: Debian's clang 19.1.7 without link-time optimisation gives p50 3.42 to 3.44 ms at one thread and 1.29 to 1.33 at four, where gcc 14.2.0 with it gives 3.94 to 4.00 and 1.47 to 1.50. Digests are equal, and so is the net hash over 3,600 ticks. The build took 5.9 s against 9.1 s, one build each. On the shelf, xc-trial/report.md has the rest.

Open: the gate machines (deb19, rob1), the client's frame, clang with link-time optimisation (needs lld), and what it asks of CI and a new host. The older trial with zig's clang 22 looked at build time only, and there the client took longer (15.3 s against 8.9 s).


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
