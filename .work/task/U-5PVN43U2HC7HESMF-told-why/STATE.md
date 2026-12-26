---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - No frame waits on the join, from the first one drawn to the first snapshot
  - The line names the host that is looked up, so that a misspelt name shows itself
  - 'A start or a join that fails says in plain words what is wrong and what to try: in the window once there is one, else on the console and, in a run someone plays, in a box of the system''s own'
  - The same for a host of another version, a port already taken and a save that cannot be read
  - The owner has judged the words
---

# task/told-why

## Purpose
Friends of the owner will start the game by a double click and join by a pasted line. A game that does not start shows them nothing, and a join that fails only the program's own words, so the owner would be asked each time. The window also stands still for up to 5 s while a host does not answer, and the system may offer to end the game.

## Scope
In: the wait for a host from its name to the first snapshot; what a failed start, a failed join and a server that cannot start say.
Out: a screen to join or host from (the owner's answer on drive-calls/2026-12-26h-with-friends, how-to-join); telling a player whose key was not known (B-BPZWWX7J4E55OCQ3); a key that outlives its host's address (B-J2UIWAQLN46BHHPU).

## Context & constraints
- Promoted from B-HEZKKKVJFFLNK6GH and B-GM4VY3ALD3TVIRNT, both found in reviews on 2026-12-26.
- A run no one watches, a bench or a test is never held up by a message.
- `client/served.pmr#ask` is the join, `client/seek.pmr` the lookup, whose empty field and line the join can go on with.
- With the options open during the wait the panel says "The battle goes on.", and its edge covers half of the line below it, which names Escape as the key that closes the game while Escape then closes the panel. The line about a silent host is covered the same way.
- SDL shows a plain message box without a window or OpenGL of ours, on Windows too. The packed SDL 3.2.10 ends in a crash on X11 when libXi cannot be loaded; every common desktop has it.

## Next
A worker builds it on the branch told-why; then an independent review, and the words go to the owner on a sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
