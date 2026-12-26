---
phase: execute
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
A worker builds it on the branch windows-holds-up (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-windows-holds-up.md); then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
