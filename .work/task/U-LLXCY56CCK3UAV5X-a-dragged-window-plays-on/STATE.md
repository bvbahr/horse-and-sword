---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - 'While a player holds the window by its title bar or edge on Windows for ten seconds, their man stays theirs: the host hears from the client all the while, and no AI takes the man over'
  - 'What was held or pressed as the drag began does not run on by itself: the man stands, or does what the game does today when the window loses the keyboard'
  - On Linux nothing changes, and a played frame costs no more than before
  - Seen on GitHub's Windows runner with the packed game, before and after
  - mise run check passes on the merged code, GitHub's Windows run is green, and an independent review leaves nothing at medium or above
---

# task/a-dragged-window-plays-on

## Purpose
A friend on Windows who moves or sizes the game's window in mid-battle keeps their man.

## Scope
In: what the client does while Windows holds it in a drag of the window by its title bar or an edge, or in an open window menu.
Out: how the window opens and what sizes the picture (D-5MU2ALP7WVSC6ZMJ); how long a host waits for a silent player; other stalls of a client.

## Context & constraints
- Friends on Windows join a host on Linux; Windows can be tried here on GitHub's runner only, through `workflow_dispatch`, with the trial scripts of the window's task as a start (gpc21:/opt/coding/share/horse-and-sword/window/trial-tools/, `trial-branch.diff`).
- `task/play-join-or-host` is at work in the client's start and frame loop (`client/main.pmr`): touch little there.
- Every host answers only sealed joins and datagrams, and drops a player's word where its own do not go out (D-SXE6KA5N5FPAX3WO): what keeps the player's place has to be the client's real talk, both ways.
- Design by an opus subagent, code by a sonnet subagent, both at effort xhigh; reviews by GPT 6.3 astra through pi (the owner, 2026-12-31).

### Origin
Promoted from backlog: B-SKXSQ67TUCK532TN A window dragged on Windows does not take the player's man from them

### Why
While somebody drags the window by its title bar or edge on Windows, Windows holds the program, so the picture stands still, and after 3 s the host takes the player for gone and the AI leads their man until the button is let go. Seen on GitHub's runner.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
All criteria hold; it lands and closes.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The way itself, by the probe on Windows Server 2025 (gpc21:/opt/coding/share/horse-and-sword/window/held-window-probe/, runs 53055979831 and 53058294541): with SDL's own pump no hold of ten seconds had more than three turns; on the fiber each had 640 to 653, the longest 84 ms, and the picture on the screen never stood for over 144 ms.
- Linux: `client/pump_unix.pmr` calls SDL's own pump as before, and no C file is built there; `mise run check`, `net:hash`, `save:resume` and `smoke` passed on `3404bf03`, and `check` again on `b55699a6` with main merged in.
- Windows: run 53059859763 on `3404bf03` built the client with the fiber, drew its pictures and played the packed game, without a hold.
- The packed game held there for ten seconds each by its title bar, its right edge and its open menu, before and after, run 53063329135 on `5c8ae075` of a thrown-away branch (gpc21:/opt/coding/share/horse-and-sword/window/held-window-trial/, its bounds written before it ran). As main pumps, the host heard nothing for 10.4 to 10.6 s in each, and gave the man to the AI. On the fiber the longest silence was 297 ms, where a frame took 276 ms, and no seat was lost. The man, who walked with W down at the press, stood still; the march being drawn was given up; no guard, blow, order or turn of the camera came of a hold. The same held with the title bar pressed while the game had the mouse caught and another window lay in front.
- GPT 6.3 astra's last look (gpc21:/opt/coding/share/horse-and-sword/window/reviews/held-window-last.md): the mends are right, the trial shows what it claims, and nothing is left at medium or above. One of its three low findings is in the backlog; two are of the trial's own script.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the window's messages are pumped on a fiber, so that the game goes on while Windows holds the window (D-JPO7TNRHINOLNYEI)
- [x] learning: a key let go in an open window menu never reaches SDL, and a variable of the environment wins over `SDL_SetHint` but not over one with override priority (L-MFSPXQFZR72SSH7B)
- [x] backlog: the right button held on the title bar, or a title bar's button, still stops the game; dropped, as nobody holds either for 3 s in a battle, and the decision says so
