---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - Bodies are posed on several threads, and one thread gives the same picture to the pixel
  - The nearest men are drawn first, blocks come from a buffer texture with three faces each, a style without ink has no outline target, and the sky is drawn last; the stills of every style match those of main but for at most 0.1 % of the pixels
  - render_gate_crush is measured before and after on the RTX 3080 Ti, on rob1's Radeon and Intel chips and on rob1's processor, and its median frame on each card is at most 60 % of main's
  - The limits of D-BL4EQ7G7ZG3F3M3I hold, and the owner has a command that shows the gain on turd1
---

# slice/cheaper-frame

## Purpose
Make a crowded frame cost about half, so that a weak laptop has room for the shadows that come next (D-6MTCAUUJ7V3IRS4A).

## Scope
In: the five speed changes that were tried and measured in U-PMO5ZUSRPEV57FQX, built anew to the project's rules with tests
Order, one task each, reviewed and landed one by one: (1) the sky last and no outline target without ink; (2) blocks from a buffer texture, three faces each; (3) posing on several threads, then nearest first, which needs its placing step.
Out: the shadows, the grass and the glow; a block shader in parts (B-QK2QSKFZ2LS5FMKJ); what lying blood costs (B-FPU4Q7PRY24WBRDJ)

## Context & constraints
- The figures and what each change gives stand in graphics-cost/report.md on the shelf, the trial's code in gfx-cost.patch beside it: to be read, not merged.
- D-BL4EQ7G7ZG3F3M3I and D-BVLTGV3LTDOXIAG7 set the limits and the hosts. rob1 is measured under its lock (L-LMYAORUVHO3EOSPP), and its two chips as L-IQDG4DGGZLUJTBTG says.
- L-4JVKHUTOUMHGEHVO: the memory that the threads write to decides what the card pays. L-PUYFYANPURGO4E47: compare two ways within one frame.
- The campaign draws through the same block program on its own branch (U-KP5QYBLBPWI2HXXB) and waits for nothing here: its lamp list works with either way of handing over a block. Tell its session when the buffer texture has landed, since it moves its own drawing over then.
- The campaign's own renderer draws with SKY_VERT and POST_FRAG too, so a change to either is told to its session before it lands. It splits the block shader in client/shaders.pmr (P3.4, branch campaign-p3-programs) while the buffer texture changes how BLOCK_VERT gets its block: its session said on 2026-12-31 not to wait: that branch lands much later, and it carries its switches over when it merges main.
- Threads were tried on Linux only; Windows and macOS have to be thought of.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- (1) is on main as 818b4819 (U-2AP5SMR5YWB65SOS): median card time on rob1, old to new, render_gate Radeon 39.2 to 31.2 ms and HD 530 24.4 to 21.6, crush (its first 2400 frames) 106.5 to 96.8 and 104 to 86; on the 3080 Ti 1 % at 3840x2160. The slice's aim of 60 % counts from main at f58f7d35, before (1).
- (2) is on main as 6f6e6247 (U-O2AYODRULFMUHH22): crush Radeon 96.8 to 77.1 ms and HD 530 85.4 to 76.7, which is 72 % and 74 % of what the aim counts from; in full detail 92.3 to 52.7 and 50.5 to 32.4. The campaign's session has been told.
- (3) is on main as a865e5df (U-4VV65E773666WW5K): crush, from f58f7d35 to all three changes, Radeon 106.7 to 56.5 ms (53 %), HD 530 104.0 to 49.0 (47 %), 3080 Ti at 3840x2160 7.2 to 4.0 (55 %). One thread and several give the same picture but for two pixels that the card itself varies. The campaign's session has been told.
- Limits: `mise run bench:gate -- frame` on 6bfa21c2 is within on all three scenes: tiered 1.8 / 3.1 ms at p50 / p99, follow 5.1 / 7.9, crush 5.4 / 7.8, against 16.67 / 33.3 (branch gate-after-pose-crew keeps the rows, and lands with the shadows). The crush was 9.5 / 14.4 on 727090d9 that morning, before (3).
- Stills of all eight styles by day and at midnight, each change against main as it was before it: (1) none but for one pixel by one level in 4 of 16 sets of gore, (2) at most 0.0106 % of the pixels, (3) at most 0.023 %.
- turd1: `env HAS_BUILD="$HOME/has-build" mise x -- bash dev/bench-gfx.sh turd1` in a checkout of main and in one of f58f7d35, whose script and scenes are the same. Both ran through on gpc21, offscreen; nobody has run them on turd1 yet.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
