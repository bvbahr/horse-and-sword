---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - A played run opens a window that suits the display, or fills it, and the interface starts at the size for it
  - The controls card at join does not cover the practice HUD's blow panels
  - The picture, the pointer and the interface follow the window's size and pixel density while the game runs, and a window made larger or smaller shows the whole picture
  - A player's interface size that a small window held down comes back when the window grows, and one they picked is never overruled
  - Benches, pictures and scripted runs draw the size they are told, as before, and a frame costs no more than before within what the frame gate can tell
---

# task/window-fits-display

## Purpose
Players of the next playtest bring screens of their own. The game opens at 1920x1080 on every one, so the larger interface made for a large screen (U-4LNJTCGMC4GPTRFM) does nothing for them, and a window they resize shows a cut picture.

## Scope
In: the size a played run opens at; the picture, the pointer and the interface when that size changes; the controls card beside the practice HUD's blow panels.
Out: full screen and a choice of display, which are settings for later; the picture's quality on a large screen.

## Context & constraints
Promoted from B-KS5PMEPOA6OYNZRG, with B-7SEE7JC453X4R77R dropped into it. The client reads its window's size once and makes its render targets for it. Who has picked no interface size starts at the one for their window (D-E43ITKXDJEPB4LEE).

The branches own-arms, selected-standard and fall-prompt wait for the owner and change client/stage.pmr, client/render.pmr and client/main.pmr: keep the change there small.

## Next
A worker builds it on window-fits, brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-window-fits.md. Then an independent review, the frame gate on rob1 and the merge. The owner sees it when they next play; a window that fills the screen is the lead's choice, and theirs to change.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
