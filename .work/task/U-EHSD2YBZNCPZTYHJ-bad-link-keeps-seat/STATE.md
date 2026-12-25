---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - A player the host has not been able to send to for as long as a seat may be silent loses the seat to the AI, and gets it back when sends go through again
  - A client goes on through a send that fails for a moment, and says so when the host stays out of reach
  - A player whose client ended because it heard nothing from the host gets their seat back when they start it again within the time the host holds it
---

# task/bad-link-keeps-seat

## Purpose
The next playtest runs over a home network, some of it wireless. A link gone for a second must not cost a player their session, and a player whom the host cannot reach must not leave their soldiers standing.

## Scope
In: sends that fail, on the client and on the host; whose seat goes to the AI and who has it back; what a client that gives up tells the host.
Out: a machine that slept (B-F4VLCUYXVS376CLI); words on the player's screen, which are the owner's; an avatar that walks on while the host is silent (B-GWAP6ZBOD4F4J7E5).

## Context & constraints
Promoted from B-BBHSTYPLLDDYCRV3 (from U-RIPCNWCRPJXF2LLM), with the second criterion of B-F4VLCUYXVS376CLI. Today any one failed send ends the client, a client that ends on the host's silence gives up its seat's key, and a player the host hears but cannot send to keeps the seat while their client talks.

Nothing new goes over the wire. The scripts that made bad links and hostile datagrams, run under `unshare -Urn`, are kept in gpc21:/scratch/agent1/horse-and-sword/scratch/bad-link until this is done.

## Next
Built on bad-link, pushed; an independent review runs, brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-bad-link-review.md. Merges after fall-prompt, which it starts from.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- bad-link a08181f (three commits on fall-prompt 496072d), by the author: real host and clients in network namespaces. Client's link down 1 s and 4 s: plays on (496072d ended at 0.07 s); down for good: ends 5.04 s after the last snapshot. Join with the link up after 2 s: joined 0.10 s later. Host cannot send for 4 s: the AI has the seat at 3.00 s, the player again 0.06 s after sends work; 1 s and 2.5 s cost nothing. Client ended on silence and started again: same seat. check, net:hash (main's), save:resume, smoke, bench:net pass; nine deliberate breaks each fail a test.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a player's word counts for their seat only after a datagram has gone out to them, and a join is never a player's word
- [ ] learning: a send the system takes but that never arrives cannot be noticed by the host; only the player's silence shows it
- [ ] backlog: one player's dead link leaves the others without snapshots for about 0.9 s (shared send buffer); the review measures it on a bridged network
- [ ] backlog: --join with a host name fails at once while the network is down, because the name lookup does
- [ ] backlog: while the host is silent soldiers stand frozen, the own avatar still moves, and at 5 s the window closes with the reason only on the console (with B-GWAP6ZBOD4F4J7E5; the words are the owner's)
