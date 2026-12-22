---
phase: finalize
parent: U-RZFZBSQMAH5J23SH
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A key bound in controls.json (Escape) opens and closes the options screen over a battle being played, and the controls card says so; the violence key is gone
  - A checkbox there turns all graphic violence off and on at once, by mouse and by keyboard (Tab or arrows, Space or Enter), and changes nothing in the battle
  - While the screen is open the cursor is free and no key, button or wheel reaches the avatar, the camera or the orders; the battle goes on
  - The choice is kept between runs of a played client in the player's own state folder; --violence overrides it for one run and keeps nothing; shots and benches never read it
  - Colours, sizes and words are content, loaded strictly; the widgets are reusable (client/ui/widgets.pmr); the warm-up frame draws the screen
  - The owner sees it in shots at 1920x1080 and 1280x720
---

# task/t-options

## Purpose
A game options screen in battle, built on the UI toolkit, whose first option is a checkbox that turns graphic violence off and on; it replaces the F5 key.

## Scope
In: the screen (`client/ui/options.pmr`, `content/render/options.json`), the widgets and the input it is made of (`client/ui/widgets.pmr`, `client/ui/input.pmr`), the `options` key in place of `violence`, holding the player's input back while it is open, and the kept choice (`client/choices.pmr`).
Out: any other option; the battle, core/ and server/; how the gore looks (t-corpses, t-blood).

## Context & constraints
- The battle must not change: the host never hears of the choice, and the client sends it nothing but a guard and a stillness any player could.
- The battle does not pause: a co-op host waits for no one.
- A run for shots or a bench reads nothing of the player's, so it is the same for everyone.
- A client that cannot read the kept choice does not start: going on would show violence to one who had turned it off.
- The window's input is per frame: an edge is seen by whoever reads it in that frame, so what is held as the screen closes counts for the battle only once it has been let go.


## Next
Close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Played on 7ce3b36 or the build just before it (its only changes: the empty box's edge, and the mouse read only while the screen is open), in battles the client hosts itself, on llvmpipe under an Xvfb with XTest's keys and mouse and a state folder of its own. The steps and the captures, looked at one by one: `/scratch/agent2/horse-and-sword/U-YPOKLJPLNE7OXPSG/` (`play.sh`, `hand.py`, `try/<run>/`). On 7ce3b36 `mise run check` passes, `net:hash` ends in 0x657a9f6485ec381b and `mise run smoke` passes.

1. Escape opens and closes it (`try/toggle`, `try/apart`), the button "Close (Escape)" closes it by click (`try/toggle/09`) and by Tab and Enter (`try/held/4`); it opens and closes for one who fell while it was open (`try/falls`). The card's last row is the options'. No `violence` action, binding or field of the feed is left.
2. With blood and cut bodies in view, a click turned all of it off and a second on again; Space, then Tab, Down and Enter, then Shift+Tab, Up and Space did the same (`try/toggle/02` to `07`), each at once and on what lay there. `client/ui/options_test.pmr` holds the same without a window at 1920x1080, 1280x720 and 800x600, and that every text lies on the screen. No file of core/ or server/ is changed.
3. With W, D, the right button, the wheel, V, F1, F2 and F3 pressed and the mouse moved 500 px while it was open, the avatar and the camera stood where they were (`try/apart/04` and `05`); closed with W held the avatar walks on, and the view does not jerk (`06`, `07`). A left button held over the closing by Escape strikes nothing, a right one raises no guard until pressed anew (`try/held`: no blow judged; `try/guard`). The battle went on behind it (`try/toggle`). 1 and F pressed while it was open neither selected nor marched a formation, and did both after it closed (`try/orders`, in the co-op battle).
   A blow drawn back when it opens is given up: the arm comes down at once and letting go swings nothing (`try/apart/01` to `04`); the host judged one blow in that run, the one struck after the screen was closed.
4. Turned off, the next run started off (`try/kept-off`), and `--violence full` over it showed the blood and left the file as it was, by its time too (`try/full-over-off`). `{ "violence": "off" }` in the file stops the client, exit 1, naming the file and what to do; `--shots` with that file ran to its end. In a state folder that cannot be written the choice held for the run, stderr said it is not kept, and the battle went on (`try/readonly`). `client/choices_test.pmr` holds the reading, writing and refusing.
5. Everything it shows is `content/render/options.json`, read strictly: no text under 16 px, no words the font cannot draw. Window, checkbox, button, focus and foot are in `client/ui/widgets.pmr`, the input they go by in `client/ui/input.pmr`. `stage::warm_up` opens, draws and closes the screen. The HUD and the screen share one `UiRenderer` and atlas, which `main` owns.
6. `/scratch/agent2/horse-and-sword/U-YPOKLJPLNE7OXPSG/sheet/`: 1920x1080 and 1280x720, ticked and not. Open: the owner has not seen them.

After the review, played again at 1920x1080, 1280x720 and 800x600 (`fix/`):
- A click meant for the fight changes nothing. The cursor starts above the window, on no widget (`cursor_down`), and the screen does not hear the mouse until it is there: single, double and held clicks around the opening left the box ticked and no file written, and a click on the box half a second later turned it off. Placing the cursor alone was not enough: a click before the next frame still flipped the box.
- A state folder that cannot be looked into stops the client and is named; a choice that cannot be written says "This could not be saved. It lasts until you quit."

Not verified: a real display and mouse, Windows, a remote host's battle with the screen open (the loopback goes through the same client and host code), and the frame time of the open screen on a GPU.
- The owner, in chat on 2026-12-22, from the shots in drive-calls/2026-12-22d-options-screen: the look and the words are right, and "The battle goes on." stays. That was the last of criterion 6.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a player's own options live in one strict file in their state folder, shared by all hosts; a client that plays and cannot read it does not start, a flag on the command line holds for one run and is never written
- [x] learning: the fight has no event for a blow given up, but a guard raised and lowered in one tick drops a blow drawn back on the client and the host, with no swing and no cooldown (`served::stand_down`)
- [x] learning: a screen over the battle must hold back what is still pressed as it closes until it is let go, not only the frame it closes in: the strike and guard buttons are read as held, not as pressed (`controls::Taken`)
- [x] backlog: the look speed, inverted pitch and the HUD level as options, which are content or a flag today
- [x] backlog: a tool in dev/ that plays a client by scripted keys and mouse under Xvfb and captures it, since `--shots` and `--bench` never reach what a player's input does; the third task in a row wrote its own
