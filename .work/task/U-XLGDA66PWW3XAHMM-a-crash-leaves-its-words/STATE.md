---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - After a panic of a game started by a double click on Windows, its words and what the game said before are in a file in the player's state folder, and the file of the run before is still beside it
  - A game started in a shell, or by a script that reads any of what it says, says it where it does today and makes no such file
  - A second game started at the same time, and a folder that cannot be written to, neither stop a game from starting nor spoil another's file
  - The file never holds a battle's code, and it is known what else of the player and of the host stands in it
  - The player's text says where the file is and when to send it
  - Each is seen on GitHub's Windows runner, an independent review leaves nothing at medium or above, and mise run check passes on the merged code
  - The owner has seen the words that are new
awaiting: owner
awaiting_since: 2027-01-01
---

# task/a-crash-leaves-its-words

## Purpose
A friend whose game closes by itself can only say that it closed: started from its icon the game has no console, and what it says goes nowhere. Whoever helps has to ask for a start from PowerShell, and for the crash to come again.

## Scope
In: the client on Windows when its streams lead nowhere, the file they lead to instead, and the lines of the player's text about it.
Out: the server, which keeps its console. Linux, where a desktop keeps what a program says in its own log. A crash handler for faults that are no panic. Sending anything by itself.

## Context & constraints
- From B-UTTUSGY4CCAW7D5N, which came of U-CT2NBYNVWR5OPFOJ. A start that fails and an error that ends a battle are told in a box; a panic ends the program where it stands.
- D-MBVPHXXIKLJOEF36 turned down a pipe of our own, as a panic's words would die in it. A file that the streams themselves lead to has not that fault.
- D-BVXSYXYU77VZ5ZKX and L-VAN5GFWA5RCBAXYE: how the game comes to have no console, and what letting go of one leaves behind.
- A player sends the file to somebody, so what stands in it is part of the work and not an afterthought.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Hold: The owner reads the new words: drive-calls/2027-01-01-crash-words/crash-words.ask.json, question crash-words

With `keep` the unit closes; other words go into toolchain/player-readme.txt. The sheet is on the shelf.

## Evidence
On main as 68b4dd86 since 2027-01-01.
- GitHub's Windows runner, run 53126617419 on db8db65d, the whole double-click check passed:
  - The panic probe's words and what it said before are in log.txt, and the run before's file is beside it, both without a console and with one the program lets go of.
  - A game started in a shell, one whose streams a script reads, and one with its error or its output alone redirected touched no file.
  - A second game beside one that Explorer started played for 23 s and left the files alone. A sealed folder stopped no start.
- The runs before it (53113959631, 53121702073) failed for want of time at the second game: the script ran at BelowNormal (L-ILHR5YZYUBH4BL3C).
- mise run check passed on db8db65d, check:traps with 663 tests. smoke, net:hash and save:resume passed on e09280d5.
- Reviewed by GPT 6.3 astra, on the shelf as window/reviews/crash-words-r1.md and -r2.md. The second left one medium, in the runner's check alone: it could touch a player's own files where XDG_STATE_HOME is set. The check now refuses to start there; the lead looked at that mend, the reviewer did not.
- Not tried: a real crash in a battle on a player's computer, and Windows 10.

## Harvest
- [x] decision: D-HYLJTYQ5N7GUFGDD, where the file is and when none is made
- [x] learning: L-4TNKZDXBXA4GXY4C, no descriptor behind C's stderr
- [x] learning: L-ILHR5YZYUBH4BL3C, the runner's priority
- [x] backlog: B-KV7KRHCQJBAKH6K4, faults that are no panic
