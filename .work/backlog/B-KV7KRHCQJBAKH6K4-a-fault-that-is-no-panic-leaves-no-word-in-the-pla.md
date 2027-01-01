---
created: 2027-01-01
---

# B-KV7KRHCQJBAKH6K4 A fault that is no panic leaves no word in the player's log file

## Why
A panic leaves its words in the player's log file, but a fault that is no panic, such as a read of memory that is not ours or a stack that is full, ends the game on Windows without a line. The file then holds only what was said before. Windows' own Event Viewer names the module at fault, which few players will find.

## Done-when
- A game that ends by such a fault leaves a line in log.txt that says which fault it was and where, tried on the Windows runner

## Notes
- An exception filter (SetUnhandledExceptionFilter) is the usual way. It may do very little, as the program is broken by then.
- Worth doing once a friend's game has closed with nothing in its file, and not before.
