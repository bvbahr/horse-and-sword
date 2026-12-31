---
phase: finalize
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
Finalize and close.

## Evidence
On main as a865e5df (2026-12-31). `mise run check` passed on 366f1214, the code that landed, and GitHub's tests on 6bfa21c2, which has the same code. Reviewed twice by one who had not built it; every point was mended.
- Threads and sameness: client/pose_test.pmr holds blocks, emitters and tracks the same to the bit on one, two and four threads; the thread sanitizer found nothing. An agent finds his track by his own number, and core/crew.pmr asserts that no crew is run within its own run.
- Nearest first: tested, in rings of a metre.
- Threads are the cores less two, one to six. The Windows workflow passed on 4584b637 (run 52924287918), before main's last change to stopped blows was merged; it was not run again after that. The client type-checks for macOS (`pomar check client --os macos` on 6bfa21c2), which has no build.
- Stills of eight styles by day and at midnight: at most 0.023 % of the pixels differ from main's. One thread and four give the same but for two pixels, which the card itself varies between runs of one build.
- Median time of the card in render_gate_crush, its first 2400 frames, f58f7d35 to 366f1214, each with its own content: rob1's Radeon 106.7 to 56.5 ms (53 %), its HD 530 104.0 to 49.0 (47 %), two rounds each that agree within 0.3 %. gpc21's 3080 Ti at 3840x2160 7.2 to 4.0 ms (55 %) by the least of each frame over five runs (L-PUYFYANPURGO4E47), since that host was loaded; plain medians 8.2 to 5.0. The aim of 60 % is met on each.
- Placing on rob1's processor in the same runs: 6.2 to 2.5 ms and 6.9 to 2.7. Against the state before this task, as its coder measured it on rob1 (the raw rows were written over by a later run): tiered bench, card 28.9 to 28.2 ms (Radeon) and 21.6 to 20.3 (HD 530); full detail 55.5 to 53.4 and 42.0 to 36.9, its placing 12.6 to 3.8. The host's median tick in the crush rose from 3.8 to 4.2 ms there, none late.
- Not checked: arm64, a machine with more than eight hardware threads, a player who joins a running client's battle.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
