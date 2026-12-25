---
phase: finalize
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
Merged; closing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- window-fits 569c246 (two commits on b7fca55), by the author: under xfwm4 a played run opens maximised at 1366x768, 1920x1080 and 3840x2160, with no window manager it fills the display (tried at the first two); --width 1000 --height 500 gives that. Grown, shrunk, dragged, iconified, 1x1: undistorted, exit 0; orders land within 2 px of the pointer. Card clears the blow panels at 1920x1080 (18 px) and 3840x2160. --shots byte-identical to main's in six cases; bench median 3.41 ms against main's highest of 3.66 over five pairs. No leak over 300 changes of size. check, net:hash (main's), save:resume, smoke pass.
- Card time on gpc21 (RTX 3080 Ti, load 14-19), crush: median 4.40 and p99 7.98 ms at 1920x1080, 7.29 and 14.61 at 3840x2160. Not tried: Wayland, a real scaled display, Windows.
- Independent review of 569c246: window, targets and interface size sound; the card still covers what 'Your blows' says at 1366x768 and at 125 % on 1080p, and the rule that a held-down size comes back has no test. One fix round for both. Merges tried: own-arms clashes in one hunk of client/stage.pmr (take its lines with stage.renderer.aspect()); selected-standard, fall-prompt, guard-elbows, bad-link and main are clean.
- Fix round fa08187 and cd53b5a, read by the lead: right. The card shown at join goes with the player's first strike, guard or fall, else after its 12 s; one asked for with F1 stays. At 1366x768 and at 125 % on 1080p 'Your blows' reads in full after the first blow (pictures seen). Eleven deliberate breaks each fail a test, the held-down size among them. check and smoke pass.
- Frame gate on rob1, cd53b5a against main d770c39, 3,299 s (rob1's lock held by another project for about 9 min of it): the whole frame and the card are level with main's in all three scenes. The processor in crush takes 11.47 ms at the median and 17.44 at p99, within the limits of 16.67 and 33.3. Outside the spread: tiered 0.07 ms quicker than main at both, follow 0.27 ms slower at p99 (13.30 against 13.03) with its median level and no phase of it outside the spread; the change touches nothing those phases do. net:hash (main's), save:resume and smoke pass on cd53b5a.
- The card and the blow panels: clear of them at 1920x1080 and larger. On a small window, or with a larger interface, the card may lie over the left one until the player's first strike or guard, before which that panel has no blow of theirs to tell of.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a played window opens as an ordinary one, maximised, not full screen; scene targets are made anew only once the size has held for 0.1 s: D-5MU2ALP7WVSC6ZMJ
- [x] learning: on X11 SDL never sets its maximised flag for a window created maximised; its size tells: L-H7G6W4T3VSGBRAXW
- [x] backlog: a minimised client goes on drawing at full speed: B-RQO5HUIRAK3NIXM3
- [x] backlog: at 4K crush has almost no room on the card (p99 14.6 of 16.7 ms); a scale for the scene apart from the interface is now a small step: B-RQO5HUIRAK3NIXM3
- [x] backlog: at 1366x768 the controls card covers the soldier and the crosshair for its 12 s: now until the first blow only; D-M37OVUNS56YWOYYV says so
- [x] backlog: ink, grain and hatching go by pixel and look finer at 4K (the owner's call): B-RQO5HUIRAK3NIXM3
- [x] backlog: try a real scaled Wayland display and Windows; a window with a given size has no density flag: B-AS2BTNBP7J26PXXR
- [x] backlog: tell pomar about sdl3: noted on B-HVTEPPRCUFVQOQ6E
- [x] backlog: a window manager that never maximises, a second display, a failed remake, 175 % beside a wide bar at 4K: B-AS2BTNBP7J26PXXR
- [x] decision: the controls card that shows itself goes with the first strike, guard or fall: D-M37OVUNS56YWOYYV
