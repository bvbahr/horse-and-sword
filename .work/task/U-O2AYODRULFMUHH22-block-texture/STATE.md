---
phase: finalize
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
On main as 6f6e6247; closing.

## Evidence
- On main as 6f6e6247 (branch head 815a32b6), after two reviews by another agent, both "may be merged as it is", and `mise run check` on 815a32b6 with no failure.
- Shaders and limit: client/block_store.pmr with `read_block` in client/shaders.pmr; nothing is rewritten at start. client/render_linux_test.pmr draws 600 blocks with 259 to a texture, in 15 ranges, and looks at a block from every side in the picture and the shadows. Each guard was taken out once and its test failed. One gap: no test sees a range's end that is not kept to its texture, since the software driver reads zeros there.
- Stills: 586 of the eight styles, by day and at midnight, against the old client; the worst differs in 0.0106 % of its pixels.
- Median card time, old to new, 1920x1080 on rob1 and 3840x2160 on the 3080 Ti. Full: Radeon 92.3 to 52.7 ms, HD 530 50.5 to 32.4, 3080 Ti 9.0 to 5.5. Tiered: 31.2 to 29.2, 21.5 to 20.7, 3.3 to 2.5 (noisy). Crush, first 2400 frames: 96.8 to 77.1, 85.4 to 76.7, about 8.8 to 7.0 (its clock varied). Upload and submit rose by at most 0.05 ms.
- Start to the end of the first frame on rob1, main to new: Radeon 0.51 to 0.50 s, and 6.0 to 2.0 s with an empty shader cache; HD 530 0.53 s both, 17.3 s both when empty.
- Not checked: macOS, Windows, a real card with a low limit. Cloth twisted by the wind and seen nearly from its edge loses a narrow strip (33 mm at most on a standard with the wind of now).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
