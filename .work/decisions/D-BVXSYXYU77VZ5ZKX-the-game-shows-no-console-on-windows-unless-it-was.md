---
status: accepted
date: 2027-01-01
read_if:
  - you change what the client does first on Windows, its manifest, or what the pack puts into it
  - a program of ours on Windows shows, loses or waits in a console window
refs:
  - core/console_windows.pmr#let_go_if_alone
  - core/console_windows.pmr#closes_unread
  - toolchain/pack-windows.sh#add_manifest
  - .github/scripts/check-double-click.ps1
---

# D-BVXSYXYU77VZ5ZKX The game shows no console on Windows unless it was started from one, and a server that fails after a double click keeps its window

## Context
Friends start the game from its icon. Windows gives a console program a console of its own then: a black window beside the game, and closing it ends the game. The same window hides what a server that cannot start has to say, since it closes with the server.

## Decision
The game stays a console program. Its manifest asks Windows for no console where there is none to share, which Windows 11 knows from 24H2 on. On an older one the game lets go, before anything else, of a console it is alone on. The server keeps its console, and after an error waits for Enter if it is alone there, can be read and answered there, and Explorer started it.

## Why
- A program for the windows subsystem would show nothing on any Windows, but no shell waits for one, and a helper who starts the game from PowerShell would see its lines come after the prompt.
- Letting go alone leaves the console up for 20 to 190 ms. The manifest alone does nothing before 24H2.
- To be alone on a console does not mean that somebody looks at it, as a scheduled task's program is too. Only what Explorer starts has Explorer as its parent, so a server that a script, a task or a service runs never waits.

## Consequences
- What a double-clicked game says goes nowhere. A helper sees it by starting the game from PowerShell.
- On an older Windows a console still flashes up.
- A server started by another launcher, or from a batch file, closes as before.
