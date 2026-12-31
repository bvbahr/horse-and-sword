---
phase: finalize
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
Tried on both, mended, reviewed and harvested. It lands and closes.

## Evidence
Pictures and logs: gpc21:/scratch/agent1/horse-and-sword/scratch/U-IAHDIR6G2A4NV6GU-coder, until the unit closes. The bounds were written before the trials (`bounds.txt`).

- **Windows** (GitHub's runner, one display of at most 1920x1080, software OpenGL, scales of 100 to 175 %): opens maximised, one pixel of the frame on each of the screen, clicks not a pixel off, resized, moved, put away and brought back, its scale changed while played, closed in 0.1 s. The picture stands still while the window is dragged, as Windows holds the program then; after 3 s the AI has the man until the button is let go.
- **Wayland** (sway and labwc in a container, software OpenGL, 100, 150 and 200 %, two displays of unlike scale): the same holds, but for one row or column of pixels at 150 % where a side is no whole number of the desktop's units, and the last pixel of a checkbox at 200 %.
- **X11:** the same sizes before and after in 16 cases, but for the one mend (a window larger than the display is moved so that its title bar can be reached).
- **The interface's size:** as large as D-E43ITKXDJEPB4LEE asks, but on laptops of 1366x768, 1280x720 and 1280x800, which start at 100 % where their share would be about 70. The owner said on 2026-12-24 that small windows stay without another size for now (B-OKKAZNC6PQCZLVJI).
- **Mended:** Windows with only OpenGL 1.1 ended without a word (`5efe33c7`); 4K started at 175 % and not 200 between tall bars (`7af5f2a4`); a scaled Wayland desktop showed a blurred picture, a given size too large, and a title bar off the screen (`6d5395e4`); a given size larger than the display had its title bar above it (`aa702b81`); the box of a failed start lay under the console (`db923320`).
- **The five doubts:** the frame off the screen, the primary display only, the 175 % and the enlarged size were true, the last on Wayland only, and are mended. A remake of the targets that fails does end the battle by the code (`client/render.pmr`, `client/stage.pmr`); it was not brought about and is not mended.
- **Not tried:** on Windows a second display, 4K and a card maker's own driver; GNOME and KDE.
- **The review** by GPT 6.3 astra (gpc21:/opt/coding/share/horse-and-sword/window/reviews/code-review-r1.md, eight findings, one turned down): Wayland is asked for only where a display enlarges, with a second try as SDL chooses. In the container: X11 at scale 1, Wayland and sharp at 150 % and 200 %, X11 where Wayland's EGL is broken; the look for an enlarged display takes 3 ms at the median and 62 at most, where 100 were allowed. The check of those mends (code-review-r2.md) found two more points, mended in `e93bc403`: with `SDL_VIDEO_WAYLAND_SCALE_TO_DISPLAY=1` at 150 % the client before drew 1280x654 pixels blown up to 1920x981, the one after draws 1920x981.
- `mise run check` passes at `e93bc403`, `mise run smoke` (10 of 10) at `bee3c8ac`, both with main merged in. GitHub's Windows runs on the trial branch: 52965385927 before any mend, 52971087868, 52972930432, 52974065270 and 52978120078 after. On the branch itself at `bee3c8ac`: 52985675542, green, and the refusal names OpenGL 1.1.0 as older than 3.3. The two mends after it touch only what Linux runs.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: where the game asks for Wayland, D-ECSWOY6QXTXT5367
- [x] learning: how SDL picks a video driver and what it forgets, L-4W2R4AMDVIB7KL3A
- [x] learning: what a script must know to try the window on Windows, L-QBJBT22UKJITZSYJ
- [x] backlog: a card short of memory ends the battle when the window changes size, B-342EFNECVYKE43CI
- [x] backlog: a window dragged on Windows loses the player's man after 3 s, B-SKXSQ67TUCK532TN
- [x] backlog: small things, B-AFV4ZAFMIY4Q52MJ
- [x] backlog: notes to B-665L75EVPCBA3PMO (a friend's laptop), B-2FNZ2PLRVUS2VZDR (the console and the box) and B-OKKAZNC6PQCZLVJI (small laptops)
