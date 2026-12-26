---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - '`--join` with a host''s name waits for the network as it does with an address: today the name''s lookup fails at once'
  - 'A datagram the system has no room for is counted, and told once: core/net/c/udp.c takes it as sent'
  - On Windows a receive that fails for another reason than would-block, no buffers, an interrupt or a reset does not end the host for all its players
  - A Windows host whose console is closed, or told by Ctrl+Break to end, has saved a battle that a second host goes on from
---

# task/windows-holds-up

## Purpose
The owner's friends play on Windows, and the owner may host there. What fails today in the Windows half of our sockets and signals costs all players their battle.

## Scope
In: how a Windows host ends, what a failed receive or a full system means to a host, and a join by name before the network is up.
Out: a packed Windows zip (B-JC2NYBOWIDDRQ5PO), and how a stranger is kept out (B-YFIEEEHJJUOFNF53).

## Context & constraints
- Only GitHub's hosted runner has Windows here; it has no real graphics driver and no user to close a window.
- A send that fails must not cost a player their seat by itself (D-SXE6KA5N5FPAX3WO).

### Origin
Promoted from backlog: B-BBNVML7RSJFGWQGR Leftovers of a bad link: a host's name at the join, datagrams without room, receives on Windows

### Why
Leftovers of the bad link (U-EHSD2YBZNCPZTYHJ, 2026-12-25), none of which costs a player on a home network their seat.

### Done-when
- `--join` with a host's name waits for the network as it does with an address: today the name's lookup fails at once
- A datagram the system has no room for is counted, and told once: core/net/c/udp.c takes it as sent
- On Windows a receive that fails for another reason than would-block, no buffers, an interrupt or a reset does not end the host for all its players

### Notes
- The client's end on silence does not say why its sends failed.


## Next
The independent review of d8fc13e merged with main; then the fixes, a Windows run on the merge, merge, record, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- d8fc13e, on GitHub's Windows machine (run 51978372804, all green): the server ends within 0.6 s on Ctrl+Break, on its terminal window being closed and on the messages of a log off, and a second server goes on from the save each time; net:udp takes in all 30 datagrams sent between failing receives. A real log off or shutdown was not tried.
- On Linux with faults put in: receives that fail for ever end the host with a save and exit 1 after 4.9 s; 71 sends without room in 4.5 s gave one log line and cost no seat; a name unknown for 10 s was joined at 13 s with no frame above 68 ms. check, check:traps, smoke, save:resume, net:udp pass, net:hash 0x62f4b749f8746e51.
- Independent review on the merge with 35a7442: nothing high, all checks pass. One medium: the runner closed a server whose words went to a file, not to its console as a player's do; in the fix round, with a stray close message and a comment.
- 0ea8e4f after the fix round, on main: no word is said between the ask to end and the save on the disk, and taskkill asks a server to end as well. GitHub's Windows machine (run 51982686899, all green) closes a server that writes to its console: ended after 0.1 s, and a second server went on from its save. check, check:traps, smoke, save:resume, net:udp pass, net:hash 0x62f4b749f8746e51.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: GetConsoleWindow under Windows Terminal gives a hidden window that ignores WM_CLOSE; its root owner is the one to close (L-DI6RJMLJKB5A2KNA)
- [x] backlog: the join itself can hold the window up for 5 s once the address is known (B-HEZKKKVJFFLNK6GH)
- [x] backlog: closing a Linux terminal ends a host without a save (B-GOWURWF23GGCFUWG)
- [x] backlog: selecting text in the console may stop a Windows host (not measured; B-GOWURWF23GGCFUWG)
- [x] backlog: a host whose address changed hands its players new seats (B-J2UIWAQLN46BHHPU)
- [x] decision: D-SXE6KA5N5FPAX3WO's consequences name the price of a send without room
