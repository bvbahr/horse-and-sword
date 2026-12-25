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
awaiting: owner
awaiting_since: 2026-12-25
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
Hold: waits for fall-prompt, U-BI4LCQQTEHYONYD4, and so for the owner's answer on what the fall line says once a battle is decided

Done and reviewed on bad-link, bfea9bd, pushed. It waits for fall-prompt, which it starts from and which waits for the owner (decided-line on the after-the-battle sheet). Then: main brought in, all checks, merge. One nit to take along: a space missing in a comment of core/net/seating_test.pmr ("goes out:the").

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- bad-link a08181f (three commits on fall-prompt 496072d), by the author: real host and clients in network namespaces. Client's link down 1 s and 4 s: plays on (496072d ended at 0.07 s); down for good: ends 5.04 s after the last snapshot. Join with the link up after 2 s: joined 0.10 s later. Host cannot send for 4 s: the AI has the seat at 3.00 s, the player again 0.06 s after sends work; 1 s and 2.5 s cost nothing. Client ended on silence and started again: same seat. check, net:hash (main's), save:resume, smoke, bench:net pass; nine deliberate breaks each fail a test.
- Independent review of a08181f: merge; no path to a seat nobody or two command. Bridged home network, 60 s after a cut, six cases: the others got at least 19 snapshots in any second, no gap over 96 ms, no send refused. The author's 0.9 s of starvation needs the host's own end down (its neighbour entry gone). Out of reach: AI at 2.98 s, back 0.03 s after sends resume. Fix round for tests of three rules in core/net/seating.pmr.
- Fix round bfea9bd, read by the lead: right. Three tests hold the seat's rules the review broke; a word from a new address counts only once something went out there. Real host and clients again: AI at 3.01 s, back 0.02 s after sends work, the other player at 20 snapshots a second throughout; restarted after silence: same seat; five moves of port cost nothing. mise run check passes. The wiring in core/net/serve.pmr has no test: it cannot be had without a socket.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a player's word counts for their seat only after a datagram has gone out to them, and a join is never a player's word
- [ ] learning: a send the system takes but that never arrives cannot be noticed by the host; only the player's silence shows it
- [x] backlog: a player whose confirmations stopped is sent every snapshot in full, which starves the others where the host cannot resolve that player's address (recorded)
- [ ] backlog: --join with a host name fails at once while the network is down, because the name lookup does
- [ ] backlog: while the host is silent soldiers stand frozen, the own avatar still moves, and at 5 s the window closes with the reason only on the console (with B-GWAP6ZBOD4F4J7E5; the words are the owner's)
- [ ] learning: a rig that takes the host's own link down flushes its neighbour entries and shows faults a home network does not have
- [ ] backlog: a datagram the system has no room for is taken as sent, neither told nor counted (core/net/c/udp.c)
- [ ] backlog: on Windows a receive that fails with anything but would-block, no buffers, interrupt or a reset ends client or host; the client's end on silence does not say why sends failed
