# Design: a window held on Windows plays on

Read in SDL 3.2.10's sources, which the game ships, tried under wine 10, and run on Windows Server 2025 (10.0.26100), GitHub's runner. For pomar 0.2.0, which `mise.toml` pins.

## The choice: messages are pumped on a fiber

The call that takes a press on the title bar returns only at the letting go, as Windows runs a message loop of its own inside it. So the pump gets a stack of its own on the same thread, a fiber. A timer whose callback that loop runs switches back to the game in the midst of it; the game takes a whole ordinary turn, and its next pump switches back into Windows' loop. SDL's own loop drops that timer, so when the callback runs, Windows holds the window: by the title bar, an edge or the window menu. SFML's master does the same since October 2026 (`WindowImplWin32.cpp`).

No pomar code runs on the second fiber or is entered twice, and it is one thread, so OpenGL, SDL and pomar's runtime see nothing new. Every loop that shows a window pumps through `scroll::take`, so the battle, the waits, the observer and the start screen to come are covered at once.

Not taken:
- **Whole turns from an event watcher or SDL's main callbacks:** `stage::show_with` has all its state on its stack and its feed inlined, so it and the feeds in `main.pmr` would be turned inside out, under play-join-or-host's hands.
- **Only the talk, from the same watcher:** `BattleLoop.step`'s 17 parameters go through a C pointer, errors and a frame's one-time news (verdict, deaths, hits) must be kept for later, it covers the battle alone, and the picture stands still.
- **The talk on its own thread:** the frame reads and writes `Served` throughout, so locks everywhere for a stall only Windows has.
- **No Windows loop:** SDL's hit test ends in the same loop; a frame of our own loses snapping, sizing and the menu, and is a matter of look.

## What the player sees

- **While held** the picture, the battle and the sound go on, at about 64 frames a second at the most. A pulled edge refits the picture every turn.
- **Their man** does as under the open options: he stands, his guard comes down, a blow drawn back is dropped without a swing, a march being drawn is cancelled, the camera rests. Escape and F2 work as there too: it is the player who presses them.
- **At the letting go** every key counts as up; one still held counts again once it repeats or is pressed. This is needed: a key let go in the open menu never reaches SDL (seen under wine), and the man would walk on for good. The turn a hold ends in still counts as held, as a press in the hold may be told only then; a mouse button still down after it counts for nothing until it is let go.
- **The pointer** has to be free for a press on the frame (Left Alt, the options, another window in front). It is left alone while held and caught again afterwards; with Left Alt still down it may be caught for an instant and then put at the crosshair.
- **A menu opened and closed within one turn** goes unseen, as Windows hands over a timer only once nothing else waits. A key let go in it then stays down until it is pressed again, as with any menu today; that takes a press, a letting go and a closing in one frame.

## Where it goes

- `client/c/pump_windows.c`, new, about 90 lines: the fiber, the timer, SDL's message hook that drops it, `SDL_ResetKeyboard` as a hold ends. SDL's message loop is on (`SDL_WINDOWS_ENABLE_MESSAGELOOP`) for the fiber only: a poll in the game's turn would else take the button's release from Windows' loop. The hint has override priority, or a variable of the environment would win. If the fiber, the hint or the timer is not to be had, it pumps as today, whole.
- `client/pump.pmr`, `pump_windows.pmr`, `pump_unix.pmr`, new, paired as `core/net/pace*.pmr`: `run()` and `held()`; on unix `sdl3::pump_events()` and `false`.
- `client/scroll.pmr`, `take`: `pump::run()` for `sdl3::pump_events()`.
- `client/stage.pmr`, `show_with`: `Moment.screen_open` is given `screen_open or pump::held()`; the wheel and `keep_choices` go on asking for the screen itself.
- `client/controls.pmr`, `put_cursor`: nothing while held, or an open window menu loses the pointer. `client/main.pmr` stays as it is.

## Tests

None of its own (D-D4FZG3W2Q7WUFBOS): only Windows can run it, and what a hold does to the man is `aside` and `stand_down`, which have theirs. The weekly Windows run plays the packed game through the new pump, without a hold.

## Step 1: the probe, before any code

Done. A small C program holds its own window by a mouse on a second thread, with the C file as it would ship: gpc21:/opt/coding/share/horse-and-sword/window/held-window-probe/, where `bounds.txt` says what disproves what and `runs/` has what Windows said.

**The first run:** in ten-second holds of the title, the right edge and the window menu SDL's own pump stood still for 10.0 to 10.2 s. On the fiber each had 640 to 653 turns, all held, the longest 25 ms, in the menu 84 ms, where a third of the host's 3000 is allowed. A title never moved was held 3 ms after the press; W was up afterwards; twenty short drags and a quit while held went right. A pump costs 0.0127 ms, SDL's own 0.0025.

**The second run** read the picture off the screen: in holds of three seconds the same one stood for 66 ms at the longest, in the menu for 144 ms. No swap failed; those the first run said had failed had nothing drawn in them. A mouse button let go in the open menu is up for SDL, so the pump has to let go of the keys alone.

## Step 2: the trial with the packed game

From `trial-tools/trial-branch.diff`, on main and on this branch. The packed server hosts coop and its log is kept; the packed client joins at `--width 640 --height 360`, as the runner draws on its processor. For the trial the host also logs each second the longest time between two of the player's commands, and the client between two snapshots, counted whole in the second it ends in; the client also tells each frame whether the window is held, the man's place, guard and drawn blow, whether a march is being drawn and where the camera looks, and each swing and order that goes out. `trial-desk` learns to hold a key and a button.

Three holds of ten seconds, each with Left Alt down for the pointer, and each begun with something in hand that is let go after five:

- the title bar 200 px from its left end, moved 60 px, with W down;
- the right edge, moved 60 px, with a march being drawn: a formation chosen first and the pointer on ground it can go to, or none begins (`client/command.pmr`);
- the window menu, opened by a right click on the title bar and closed by Escape, with W down.

None begins with a guard up or a blow drawn back, as none can in the game as it ships: SDL keeps Alt+Space from Windows, and the title cannot be taken while a button is down inside (both seen in the second run).

| Criterion | Disproved by |
|---|---|
| The man stays theirs | in a hold over 1000 ms between two of the player's commands at the host or two snapshots at the client; or the host's log says of their seat `silent for` or `out of reach for` |
| Nothing runs on by itself | a swing or an order goes out from the press to 1 s after the letting go; or from 1 s after the press the man goes over 1 m (walking on he would go over ten), or has his guard up or a blow drawn, or a march is still being drawn; or the camera turns over 1 degree from the press to 1 s after the letting go |
| Linux and the frame's cost | on Linux the diff does more than call the same pump by another name; the probe's 0.1 ms |
| Before and after | main's run does *not* say `silent for` in the same holds, or the man was not walking, or no march being drawn, as a hold began: then the trial shows nothing |

If ordinary frames take over 300 ms there, the window has to be smaller before anything is judged.

## Not covered, and not known yet

- The right button held on the title bar, or its minimise button held: the first run stood still for all ten seconds, as those loops take the mouse's messages alone and no timer. So the man is still lost after 3 s of it. Nobody holds either for so long in a battle, so they are left. Should somebody: a message *sent* by another thread arrives in both (145 of one each 20 ms in three seconds), so a thread that sends one when a pump takes long could stand in for the timer.
- Whether an overlay that hooks the window (Steam, Discord) bears it: the runner has none.
