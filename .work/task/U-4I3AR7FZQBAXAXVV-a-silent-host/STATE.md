---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A client that slept for a minute goes on in the battle it was in
  - A player whose host is silent reads so on the screen, and why the client ended when it does
  - The own avatar is thrown back no further than a man walks in half a second after a host that stood still for 4 s is heard again, or it is written down why not
  - The owner has seen what the screen says of a silent host and is content
awaiting: owner
awaiting_since: 2026-12-26
---

# task/a-silent-host

## Purpose
A player should not lose a battle because their machine slept, nor sit before frozen soldiers and a window that closes without a word when the host is gone.

## Scope
In: the client's way back into its seat after a sleep; the own avatar after a host that stood still; what the screen says while the host is silent and once the client gave it up.
Out: a menu, choosing another host, joining again by a key press, the host's rules on seats.

## Context & constraints
The seat's key and the AI's care for an empty seat are there (D-SXE6KA5N5FPAX3WO). Runs without a player keep ending with the same error. The branch steps-back-at-a-halt also touches client/served.pmr and client/main.pmr.

### Origin
Promoted from backlog: B-F4VLCUYXVS376CLI A player whose machine slept gets back into the battle, and one who hears nothing is told so

### Why
A client that stood still, or whose link failed for a while, keeps its seat, but two things still cost the player their session or their patience:
- A machine that slept: on Linux the clock does not run meanwhile, so nothing counts as stood still, the host's news lies too far ahead, and the client ends while the host is sending to it.
- While the host is silent the soldiers stand frozen, and after 5 s the window closes, with the reason on the console only.

### Done-when
- A client that slept for a minute goes on in the battle it was in
- A player whose host is silent reads so on the screen, and why the client ended when it does

### Notes
From the reviews of U-GNLDTZE3QVLD75D2 (2026-12-24).
- A sure way for the first: when news lies beyond the reach, say the join again with the key. The same key and seat back means the same host, further on; a host begun anew hands out another key. No new field on the wire, and it would take the place of the widened reach (core/net/snapshot.pmr, `behind`).
- The message on the screen is the owner's call.
- Small things found beside it: commands and fight datagrams are held to `wire.datagram_bytes` by no code (about 700 bytes at most, so only a value set far lower would show it); the wait for the first snapshot begins again with every datagram of one; no test covers that a frame counts its silence at all, only how it is counted.


## Next
Hold: The owner reads the line about a silent host on the next sheet

Merged. The line and its words go on the owner's next sheet, with the sign of the selected company (U-FBJZPJOUGJMMULBR); pictures and clip in gpc21:/scratch/agent1/horse-and-sword/scratch/silent-host/pictures.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on the branch a-silent-host, 8bf54f0 (2026-12-26). By the author's runs, bounds and logs in gpc21:/scratch/agent1/horse-and-sword/scratch/silent-host/: a client stopped for 60 s with its clock held back goes on in its seat, the view right after 0.42 s, where main ends; a host begun anew on the port is not taken for its own; a host stopped for 4 s while the player runs throws the avatar back 0.25 to 0.53 m on the screen, 14.40 on main, the bound 0.72, with 1.05 m to correct beneath (1.72 riding); a host stopped for good is named on the screen from 1.5 s on and as gone after 5 s. Not checked: a real suspend, a real card, two machines.
- Independent review of 8bf54f0 (2026-12-26, Claude Fable, own runs): sound, may be merged; the way back into the seat holds for lost and doubled answers, a seat taken by another, a fallen or watching player and a host begun anew. To stand after 250 ms of silence harms no player at 1 % loss and 20 ms of jitter. Medium: a client that gave up is deaf, so a host back after 6 s costs a restart; going on to listen was tried and works. Low: by_clock guards the silence in five places; a vouched tick never lapses, which gives a forger nothing they do not have already.
- The last look at the fixes, 3de17bf (2026-12-26, Claude Fable): merge. Listening on breaks nothing; a player who closes the window while the host does not answer keeps their seat's key. By the author's runs: a host stopped for 8 s is gone on with after 0.10 s and 0.54 m back; a link cut for 8 s after 0.46 to 0.49 s with all orders taken and one jump of 9.2 to 9.6 m, since the host repeats a runner's last input for 3 s (B-443U5V5DZOIJNMS3); 60 s of sleep as before.
- With main in it, d774333: check 279+197+3+2+3, net:hash as main's (0x62f4b749f8746e51), save:resume pass.
- On the same d774333: smoke and check:traps (279) pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
