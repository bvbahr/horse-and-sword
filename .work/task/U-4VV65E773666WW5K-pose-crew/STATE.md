---
phase: execute
parent: U-LDNVVJPF4Y7B3LRW
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - The bodies of a frame are placed on several threads; a test holds the blocks, the emitters and the kept tracks to be the same to the bit on one, two and four threads, over several frames with fighting men, fresh corpses, lamps, all tiers and the player's own body
  - 'No two threads touch the same track: how an agent finds his is one rule, and a test or an assert fails when two share one'
  - Men are drawn from the nearest to the farthest; a test fails when they are not
  - The number of threads follows the machine's cores and leaves room for the host's thread; one core works without helpers, the Windows workflow passes, and the code type-checks for macOS, which has no build yet (D-C53ANT7UUF3ZO2YD)
  - Stills of all eight styles, by day and at midnight, match those of main but for at most 0.1 % of the pixels, and one thread and several give identical ones
  - render_gate_crush, the tiered and the full bench are measured before and after on gpc21's card, on rob1's two chips and on rob1's processor; the slice's aim (the crush's median frame at most 60 % of main's at f58f7d35 on each card) is met, or the miss is told with its size
---

# task/pose-crew

## Purpose
Take the largest part of the client's own work in a crowded frame off the one thread that does it, and spare the card the men whom nearer men hide.

## Scope
In: placing the bodies on several threads; drawing men from the nearest to the farthest
Out: sending limbs in place of blocks, a cheaper ground or cheaper surfaces, other work on threads

## Context & constraints
- Branch pose-crew, begun on block-texture (U-O2AYODRULFMUHH22) before that landed.
- The trial's crew (P1, P2 and P6 in graphics-cost/report.md and gfx-cost.patch on the shelf) is to be read, not merged: the posing has changed since, with weapon contact and corpses.
- D-2SOAG5C5F64A75TA: all guards are settled before any man is drawn, so that step stays before the threads.
- core/battle/runner.pmr deals its pieces out to threads already (D-RPXTEBYEFLLWUSEA, L-5WB3JRGUEWTIHQZC); L-YIIHWFQG5A7WSGL2 says what a thread may allocate.
- L-4JVKHUTOUMHGEHVO: the memory that the threads write to decides what the card pays.
- Threads were tried on Linux only.

## Next
Built on branch pose-crew (ef7cbd05). An independent review, the full check and GitHub's Windows workflow (run 52915960008) are under way; then mends, landing, records.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
