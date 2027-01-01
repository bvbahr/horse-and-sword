---
status: accepted
date: 2027-01-01
read_if:
  - you change where the client's output goes, or what it says at its start or end
  - you add a line to the client or its own host that names a player, an address or a battle's code
  - a friend's game closed by itself and you want to know why
refs:
  - client/log_file.pmr#keep
  - core/console_windows.pmr#lead
  - toolchain/player-readme.txt
---

# D-HYLJTYQ5N7GUFGDD A game on Windows that nobody reads keeps what it says in log.txt, and the run before's beside it

## Context
A game started from its icon on Windows says what it says to nobody. A friend whose game closes by itself can only say that it closed, and a start from a shell to read more means that the crash has to come again.

## Decision
A game on Windows of which nobody reads either output stream leads both to `log.txt` in the player's state folder, and keeps the file of the run before beside it as `log-before.txt`. Where either stream is read, or the file cannot be made, or another game holds it, no file is made and the game starts as ever.

## Why
- The streams themselves lead to the file, so a panic's words land there too. A pipe of our own would lose them with the program that reads it (D-MBVPHXXIKLJOEF36).
- Two files, because a player starts the game again before they ask anybody, and more than two would only ask them which to send.
- Nothing is sent by itself and nobody is asked: the file can hold the player's Windows name and the addresses of those they played with, so it is theirs to hand on. A battle's code is never in it, as it lets others in.
- Not on Linux, where a desktop keeps what a program says in a log of its own.
- The server keeps its console, where whoever runs it reads it.

## Consequences
- A script that redirects nothing starts a game that nobody reads, and gets the file as a double click does: the game cannot tell the two apart.
- A second game beside the first has no file of its own.
- A fault that is no panic leaves only what was said before it.
