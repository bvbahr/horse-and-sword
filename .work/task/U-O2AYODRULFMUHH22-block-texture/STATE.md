---
phase: execute
parent: U-LDNVVJPF4Y7B3LRW
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - The vertex shaders of the picture and of the shadows read a block from a buffer texture and draw only its three faces turned to the eye or the sun; the shaders are written that way, not rewritten when the game starts
  - A driver that allows no more than the 65,536 texels OpenGL promises draws every block once, in several goes; a test fails when a block at the limit is left out or drawn twice, and another when a face that can be seen is missing
  - Stills of all eight styles, by day and at midnight, match those of main but for at most 0.1 % of the pixels
  - render_gate_crush, the tiered and the full bench are measured against main in turn on gpc21's card and on rob1's Radeon and Intel chips, with the processor's upload and submit; no median is worse than the noise, and the full bench is faster on each card
---

# task/block-texture

## Purpose
Make each block cost the card a third to a half less in the picture and three to five times less in the shadows, which come next and draw every soldier once more.

## Scope
In: how blocks reach BLOCK_VERT and SHADOW_VERT, the draw calls and buffers in client/render.pmr, and the tests
Out: threads and the order of the men (the third task), the block shader's surfaces (the campaign's P3.4), any change of the look

## Context & constraints
- The trial is P3 in graphics-cost/report.md on the shelf, `client/gathered.pmr` in gfx-cost.patch beside it, to be read and not merged: 256 blocks to an instance, four texels a block. In full detail it saved 3.3 ms on the 3080 Ti, 42 on the Radeon and 17 on the HD 530; tiered 0.2, 2.3 and 0.9.
- What the trial left out: it did not ask the driver for its limit of texels, it rewrote the shaders' heads at start, and macOS was not tried.
- Where two faces lie in one plane, which of them wins may change with the order of drawing: 0.001 % of the pixels in the trial.
- L-4JVKHUTOUMHGEHVO: the buffer's usage word decides where the memory lies, and only the card's own time shows it.
- The campaign draws with the same BLOCK_VERT and SHADOW_VERT; its lamp list is one function called from main(). Its session (has-run-2-1) is told what changes for it before this lands.
- It starts on top of sky-last (U-2AP5SMR5YWB65SOS), which changes the same file.

## Next
A coder builds it on branch block-texture, on top of sky-last's bbe6f07a. Then a review by another, `mise run check`, a word to the campaign's session on what its renderer must bind, and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
