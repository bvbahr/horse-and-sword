# Design: a window held on Windows plays on

Read in SDL 3.2.10's sources, which the game ships, and tried under wine 10, whose move loop is not the Windows kernel's. Nothing has run on Windows yet, so step 1 comes before any code. For pomar 0.2.0, which `mise.toml` pins.

## The choice: messages are pumped on a fiber

The call that takes a press on the title bar returns only at the letting go, as Windows runs a message loop of its own inside it. So the pump gets a stack of its own on the same thread, a fiber. A timer whose callback any such loop runs switches back to the game in the midst of it; the game takes a whole ordinary turn, and its next pump switches back into Windows' loop. SDL's own loop drops that timer, so when the callback runs, Windows holds the window, whichever loop it is: a drag, an edge, the window menu. SFML's master does the same since October 2026 (`WindowImplWin32.cpp`).

No pomar code runs on the second fiber or is entered twice, and it is one thread, so OpenGL, SDL and pomar's runtime see nothing new. Every loop that shows a window pumps through `scroll::take`, so the battle, the waits, the observer and the start screen to come are covered at once.

Not taken:
- **Whole turns from an event watcher or SDL's main callbacks:** `stage::show_with` has all its state on its stack and its feed inlined, so it and the feeds in `main.pmr` would be turned inside out, under play-join-or-host's hands.
- **Only the talk, from the same watcher:** the fallback if step 1 fails. `BattleLoop.step`'s 17 parameters go through a C pointer, errors and a frame's one-time news (verdict, deaths, hits) must be kept for later, it covers the battle alone, and the picture stands still.
- **The talk on its own thread:** the frame reads and writes `Served` throughout, so locks everywhere for a stall only Windows has.
- **No Windows loop:** SDL's hit test ends in the same loop; a frame of our own loses snapping, sizing and the menu, and is a matter of look.

## What the player sees

- **While held** the picture, the battle and the sound go on, at about 64 frames a second at the most. A pulled edge refits the picture every turn.
- **Their man** does as under the open options: he stands, his guard comes down, a blow drawn back is dropped without a swing, a march being drawn is cancelled, the camera rests.
- **At the letting go** every key counts as up; one still held counts again once it repeats or is pressed. This is needed: a key let go in the open menu never reaches SDL (seen under wine), and the man would walk on for good.
- **The pointer** has to be free for a press on the frame (Left Alt, the options, another window in front). It is left alone while held and caught again afterwards; with Left Alt still down it may be caught for an instant and then put at the crosshair.

## Where it goes

- `client/c/pump_windows.c`, new, about 70 lines: the fiber, the timer, SDL's message hook that drops it, `SDL_ResetKeyboard` as a hold ends. SDL's message loop is on (`SDL_WINDOWS_ENABLE_MESSAGELOOP`) for the fiber only: a poll in the game's turn would else take the button's release from Windows' loop. Without a fiber it pumps as today.
- `client/pump.pmr`, `pump_windows.pmr`, `pump_unix.pmr`, new, paired as `core/net/pace*.pmr`: `run()` and `held()`; on unix `sdl3::pump_events()` and `false`.
- `client/scroll.pmr`, `take`: `pump::run()` for `sdl3::pump_events()`.
- `client/stage.pmr`, `show_with`: `Moment.screen_open` is given `screen_open or pump::held()`; the wheel and `keep_choices` go on asking for the screen itself.
- `client/controls.pmr`, `put_cursor`: nothing while held, or an open window menu loses the pointer.
- `client/main.pmr`: nothing.

## Tests

None of its own (D-D4FZG3W2Q7WUFBOS): only Windows can run it, and what a hold does to the man is `aside` and `stand_down`, which have theirs. The weekly Windows run plays the packed game through the new pump, without a hold. The switch out of the kernel's loop, the drag, the menu and the host's side can only be seen on the runner.

## Step 1: the probe, before any code

A small C program that holds its own window by a mouse on a second thread, with the C file as it would ship: gpc21:/scratch/agent1/horse-and-sword/scratch/U-LLXCY56CCK3UAV5X-design/probe/. On a branch that is thrown away, put that folder at `probe/` and its `windows.yml` over `.github/workflows/windows.yml`, push, and `gh workflow run windows.yml --ref <branch>`.

It holds for ten seconds each the title never moved, moved then still, and moved throughout, the right edge, and the window menu; then twenty short drags, and a quit while held. **Disproved by** (`bounds.txt`) a turn over 1000 ms, a third of the host's 3000; no turn said to be held; a window over 2 px from where the pointer took it; a hold that ends 200 ms before the button does or 1000 after; W still down after it; a failed swap; an exit but 0; a pump that costs 0.1 ms more than SDL's own. With SDL's own pump it must stand still for the ten seconds, or the probe shows nothing.

Under wine SDL's own pump stood still for 10.0 to 10.2 s in each hold; on the fiber no turn took over 111 ms, every bound held, and a pump costs 0.02 ms either way.

## Step 2: the trial with the packed game

From `trial-tools/trial-branch.diff`, on main and on this branch. The packed server hosts coop and its log is kept; the packed client joins at `--width 640 --height 360`, as the runner draws on its processor. `trial.pmr` also says each second whether the window is held, the host's newest tick, and the man's place, guard and drawn blow; `trial-desk` learns to hold a key and to right-click. The script moves the mouse once, holds Left Alt and W, presses the title bar 200 px from its left end, moves 60 px, lets W go after five seconds and the button after ten; then the same at the right edge, and with the window menu, closed by Escape.

| Criterion | Disproved by |
|---|---|
| The man stays theirs | the server's log says `the AI commands it` (it heard nothing for 3 s), or the host's newest tick stands still for a second (nothing came back) |
| Nothing runs on by itself | from 1 s after the press to 1 s after the letting go the man goes over 1 m (walking on he would go over ten), or has his guard up or a blow drawn |
| Linux and the frame's cost | on Linux the diff does more than call the same pump by another name; the probe's 0.1 ms |
| Before and after | main's run does *not* say `silent for` in the same holds: then the trial shows nothing |

If ordinary frames take over 300 ms there, the window has to be smaller before anything is judged.

## Not known yet

- Whether the kernel's move loop bears the switch: step 1, and the smallest thing that can tell.
- Whether a title pressed and not moved starts the loop at once. Windows may wait half a second first, which the bound allows.
- Whether an overlay that hooks the window (Steam, Discord) bears it: the runner has none.
- The right button held down on the title bar stands still under wine until the menu opens, and a held close, minimise or maximise button may too. Neither is in this unit; the probe tells of two of them for information.
