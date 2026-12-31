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
The words and pictures go to the owner on a sheet, drive-calls/told-why; until they have judged them the task stays open.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- f308310: the longest frame of a join that nothing answers is 11.6 ms by name and 10.9 ms by address, the middle of twelve rounds each, within what the same field spreads over without a join (16.4 ms); before it stood still for 5.0 s. A first bound, pair by pair, failed: longer with a join in 6 of 10 pairs, by up to 6 ms; the review judges whether the second was right to replace it. The window closed within 31 ms at every moment tried. Every message seen whole at 1280x720 and 854x480. The box is asked for once in each of 11 failing played runs and never in a run with --frames, --bench or --shots. check, smoke, save:resume, net:udp, check:traps pass, net:hash 0x62f4b749f8746e51.
- f308310 on GitHub's Windows machine (run 51990590246, all green): Windows tells a port in use and an address of another machine as those two, and a server still ends and saves in all four ways. The box on a double click was not seen there.
- Independent review of f308310: nothing high, two medium, both from the join that never gives up. A player whose accepts are lost takes a new seat every 3.25 s, all eight in 26 s (seen); what a host says during the wait stays in the run's memory, so a broken or hostile one ends the game after about 2 minutes (seen). To replace the first frame bound was right; the second is loose and does not rule out about 2 ms on a join by name. No wait of 250 ms or more in 51 runs, the longest frame 27.8 ms.
- The fixes for both medium findings were looked at again on 2026-12-26: nothing left that holds the merge.
- 82f42aa0, main merged in after 954 commits, as its coder reports it: check, smoke, save:resume and net:udp pass, net:hash is equal to main's (0xb4d8adfb2d5dcdcc at tick 1800, 0x38b19e54721abfb7 at 3600). check:traps failed on one time-out, test_tactical_flank_and_coop_1t_4t_save_v20_parity at its 10 s, which the branch does not touch and which takes 9.8 s here and 10.6 s with main's copy; with 3 minutes a test, 593 of 593 pass. The longest frame was 23 ms during a join and 40 ms at the start of an own battle, at a load of 35 to 65 (disproved by 250 ms). A player whose accepts are lost only ever held one seat. Each failure gave one box in a played run, and none with --frames, --bench or --shots.
- The bound "no memory is taken while waiting" did not hold as it was set: the process grew by one step of 2 MB between 30 s and 150 s in four of five runs, and by about 3 MB up to 70 s in one more, then not at all up to 480 s. With huge pages off, what is allocated stayed level from 10 s to 480 s, so the coder puts the steps down to the kernel's huge pages. Not compared with main.
- 82f42aa0 on GitHub's Windows machine (run 52954947587): all green.
- Independent review of the merge (gpt-6.3-astra): one high, six medium, three low. High: a player who was taken in and then heard nothing for 3 s lost their seat and was never seated again, while the notice said that the game went on trying. That, the memory a repeated answer takes, an unreadable save or key told as a missing one, and a missing test of a join no one watches were mended in 43b1297c..cd2d839b; each fix was broken once and its test failed. Turned down: an incomplete first snapshot (as on main), the key's write in a frame, the feed left without its cleanup (as on main), and two about flags of developers.
- cd2d839b: check passes. smoke, save:resume, net:udp and net:hash (equal to main's) pass on fb704cab, after which only a test changed. In a real window with 9 s of lost news the battle opened in the same seat. GitHub's Windows run 52960268535 on it is green.
- The reviewer's one look at those fixes left two medium points and a low one: a late "full" ended a join that had worked, news of fights before the first snapshot was kept without end, and the words for a save that does not fit named a cause that need not be the one. 98fa5bbe, 77e70a46 and ca075929 take all three away by doing less; the lead read them, the reviewer did not see them again. The host sends no such news before the player has confirmed a snapshot (core/net/room.pmr#fights_for), so nothing is lost by not hearing it.
- ca075929, with nothing newer on main: check, smoke, save:resume, net:udp and net:hash pass. Not run on Windows, as none of the three touches what differs there.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: what a player reads in the window is content; what may be told before content is found is code (core/told.pmr)
- [ ] backlog: a server started by a double click on Windows closes before its words are read; a --save that cannot be written is told only at the first save (look again: main's writer now starts before the host); a content file that is no JSON is not named
- [ ] backlog: a player who joins again during a battle is not told that the host refuses them (client/served.pmr passes over Refused); the line about a silent host lies over the last rows of the card of the controls in the first 12 s, on main too
- [ ] backlog: what is left of the wait for the first snapshot: a repeated join does not count as hearing from the player, so the host lapses the seat every 3 s and the AI commands it in between (seating::sit); a host started anew without its save does not answer such a join, so the player reads that it does not answer; snapshots of which some datagrams never arrive hold the join without a word, on main too; the key's write holds one frame on a slow disk
- [ ] backlog: test_tactical_flank_and_coop_1t_4t_save_v20_parity takes about as long as the 10 s it has in check:traps
- [ ] backlog: a Wayland desktop with neither zenity nor Xwayland shows no box when a start fails
