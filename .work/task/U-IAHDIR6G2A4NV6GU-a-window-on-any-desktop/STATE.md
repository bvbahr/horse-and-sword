---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - The played window has been opened, resized and closed on Windows, and on a Wayland desktop with scaling, with the picture, the pointer and the interface right
  - Whatever was found wrong there is mended, or stands in the backlog with what it costs a player
---

# task/a-window-on-any-desktop

## Purpose
The owner's friends bring laptops with Windows, screens that enlarge everything and second displays. The first thing they see is the window, and nobody has seen it on any of these.

## Scope
In: the played window opened, resized, moved, put away and closed on Windows and on Wayland, scaled and not; a second display; the system's box of a failed start on Windows; mending what is wrong.
Out: full screen and a choice of display, which are the owner's; the black console window beside the game (B-2FNZ2PLRVUS2VZDR); real graphics drivers, which only a friend's machine has.

## Context & constraints
- A played run given no size opens maximised with its frame (D-5MU2ALP7WVSC6ZMJ). A run nobody plays draws the size it is told on any display, or its pictures and figures would not compare.
- GitHub's runner is the only Windows we have, with software OpenGL and a desktop without anyone at it. gpc21 has X11 only; a Wayland desktop has to run in a container, on software OpenGL too.
- What reading the code leaves in doubt (from U-J6YUO5JNI74I3YRN):
  - Under a window manager that never maximises, the window's frame hangs off the screen.
  - The room is asked of the primary display, though the window may open on another, smaller one.
  - At 4K, bars of more than 160 px either way start the interface at 175 % and not 200; a maximised window on Windows 11 comes close to it.
  - A window given its size has no density flag, so a scaled desktop enlarges it.
  - A remake of the targets that fails ends the battle.

## Next
A worker tries the window on both and mends what is wrong, on the branch a-window-on-any-desktop; then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
