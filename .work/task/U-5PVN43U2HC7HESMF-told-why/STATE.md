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
One fix round on f308310 (a lost accept gets its seat again, the wait takes no lasting memory, a denied port, a lost network and an own network that is down are told as such), one look at the fixes, a Windows run, merge; then the words to the owner on a sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- f308310: the longest frame of a join that nothing answers is 11.6 ms by name and 10.9 ms by address, the middle of twelve rounds each, within what the same field spreads over without a join (16.4 ms); before it stood still for 5.0 s. A first bound, pair by pair, failed: longer with a join in 6 of 10 pairs, by up to 6 ms; the review judges whether the second was right to replace it. The window closed within 31 ms at every moment tried. Every message seen whole at 1280x720 and 854x480. The box is asked for once in each of 11 failing played runs and never in a run with --frames, --bench or --shots. check, smoke, save:resume, net:udp, check:traps pass, net:hash 0x62f4b749f8746e51.
- f308310 on GitHub's Windows machine (run 51990590246, all green): Windows tells a port in use and an address of another machine as those two, and a server still ends and saves in all four ways. The box on a double click was not seen there.
- Independent review of f308310: nothing high, two medium, both from the join that never gives up. A player whose accepts are lost takes a new seat every 3.25 s, all eight in 26 s (seen); what a host says during the wait stays in the run's memory, so a broken or hostile one ends the game after about 2 minutes (seen). To replace the first frame bound was right; the second is loose and does not rule out about 2 ms on a join by name. No wait of 250 ms or more in 51 runs, the longest frame 27.8 ms.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: what a player reads in the window is content; what may be told before content is found is code (core/told.pmr)
- [ ] backlog: the options panel is cut off in a window 480 px high; a server started by a double click on Windows closes before its words are read; a --save that cannot be written is told only at the first save; a content file that is no JSON is not named
- [ ] backlog: a Wayland desktop with neither zenity nor Xwayland shows no box when a start fails
