---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - Started by a double click on Windows the game leaves no console window on the screen
  - Started in PowerShell, Command Prompt or Windows Terminal it still says there what it says today, the shell still waits for it, and a script still reads it
  - A start that fails is still told to the player, in a box that has the keyboard, and so is a failure in the middle of a battle
  - A server that was started by a double click and ends with an error keeps its window until its words are read, and one that a script or a shell started never waits
  - Each is seen on GitHub's Windows runner, an independent review leaves nothing at medium or above, and mise run check passes on the merged code
  - The owner has seen it and the words that are new
awaiting: owner
awaiting_since: 2027-01-01
---

# task/a-double-click-on-windows

## Purpose
Friends start the game from its icon. Today that opens a black console window beside it, which looks broken to who has never seen one, and closing it ends the game. A server started that way has the opposite fault: its window closes before anybody has read why it could not start.

## Scope
In: the console of the game and of the server on Windows when they are started from the desktop; the line of the player text about the black window; what the server adds so that its window stays.
Out: an icon for the programs, which is the owner's (asked with the pictures of this unit). The box on a bare Wayland desktop and the damaged file's name (B-Q3EGQHVZHYEQPWI7). Other words of the messages, which wait for the owner (U-5PVN43U2HC7HESMF).

## Context & constraints
- From B-2FNZ2PLRVUS2VZDR, and the server's part of B-Q3EGQHVZHYEQPWI7.
- All that client and server say goes through one queue and a thread that writes it (core/lines, D-MBVPHXXIKLJOEF36). A program that lets its console go has to keep that in order, and what the game says for a helper has to be found somewhere or be known to be lost.
- The console takes the keyboard from the box of a failed start, and the game once opened behind it (U-IAHDIR6G2A4NV6GU, on GitHub's runner).
- L-DI6RJMLJKB5A2KNA: under Windows Terminal the window a program finds as its console's is not the one its user sees.
- The ways there are, to be weighed by what a player sees and not by what is easiest: a manifest that tells Windows 11 to give no console of its own (`consoleAllocationPolicy`, from 24H2 on), letting go of a console nobody else is in (Windows 10 too, with a flash), or a program for the windows subsystem that takes its parent's console (the shell then no longer waits).
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Hold: The owner judges the new line and answers about an icon on drive-calls/2027-01-01-double-click (enter-words, program-icon)

It is on main (2207303a). With `keep` it closes; other words go into server/main.pmr#hold_window and the runner's check, which looks for the line.

## Evidence
The ways were weighed on GitHub's runners with a stand-in program (run 53103488321: Server 2022, Server 2025, Windows 11 on ARM; the shelf's `window/double-click-trial/`). The product's own check, `.github/scripts/check-double-click.ps1`, runs in every Windows run on Server 2025.

- **No console window after a double click:** run 53108104218, the packed game and the same game without its manifest, which is how a Windows before 11 24H2 takes it; each had the keyboard. Before 24H2 a console flashes: 20–40 ms in the classic console, 75–190 ms in Windows Terminal (the stand-in, on the three systems).
- **Shells and scripts as before:** the same run typed host, join and resume in PowerShell and read what they said; a script that started the game with its streams in files read them. Command Prompt and Windows Terminal, and that the shell waits: the stand-in alone, in 5 starts on each system.
- **A failed start:** a box with the keyboard and no console, closed by Enter. A failure in the middle of a battle goes through the same box and was not tried on Windows.
- **The server:** after a double click its window stayed until Enter; closed instead, the server was gone in 57 ms; started by a script it waited for nobody. Under wine Space did not end the wait and Enter did. Not tried: a failure once the battle runs.
- **Checks on the code of 808bc890:** `mise run check` passed, `mise run check:traps` passed with 663 tests. Review by GPT 6.3 astra (the shelf's `window/reviews/double-click-r1.md`): nothing at medium or above, 6 low; 2 mended, 4 dropped as too rare to cost a player anything.

Not covered: a real Windows 10, a `.bat` (its window is its own and stays), a server that panics, a server started from another launcher than the desktop.

## Harvest
- [x] decision: why the game shows no console and a failed server holds its window (D-BVXSYXYU77VZ5ZKX)
- [x] learning: what letting go of a console leaves behind (L-VAN5GFWA5RCBAXYE)
- [x] backlog: a crash after a double click leaves nothing for a helper (B-UTTUSGY4CCAW7D5N)
