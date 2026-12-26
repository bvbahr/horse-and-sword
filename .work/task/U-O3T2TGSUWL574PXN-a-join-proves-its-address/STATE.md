---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A client is seated only after returning a cookie the host checks without keeping state, and an address that has returned none is sent no more than it sent
  - '`hear` in core/net/serve.pmr stops draining datagrams at a budget, so a flood cannot starve the tick'
  - A player already seated is not moved to an address that has not returned a cookie
  - A join over a LAN takes one round trip longer than before and no more
---

# task/a-join-proves-its-address

## Purpose
The owner wants to play over the internet with a forwarded port. Before a host may listen there, nobody may have it flood a stranger, or hold up its battle by sending it rubbish.

## Scope
In: the cookie a join returns, the same for a seat that moves to a new address, a budget for what the host reads in a turn, and three faults that only a flood brings out.
Out: encryption, and whether a key alone may still move a seat at all, both the owner's (B-BPFNBZF53ICSICUA): a valid key moves the seat as today, once its new address has shown that it hears the host.

## Context & constraints
- The handshake's version steps; its frozen prefix and the save's version stay.
- A host that stood still reads all its players sent meanwhile before it goes on (D-AGRXALHK7P2ESDDY), which a budget must not cut.
- Not a part of M2, whose open steps all wait for the owner; it is the next backlog item by the owner's own order (B-665L75EVPCBA3PMO).

### Origin
Promoted from backlog: B-ZKFYLQWY6ML4LXL5 The UDP session layer's internet-play parts: anti-flood cookie, a budget for `hear`, encryption

### Why
M1's slices build the rest of the session layer (D-UMJTEI2HUZCMKOKL). What waits is what only matters once the host listens beyond friends on a LAN, which is internet play (B-665L75EVPCBA3PMO): until then a host on a public address can be used to flood a third party, a flood of datagrams can starve the tick, and traffic and the address-change rule are open to anyone on the path.

### Done-when
- A client is seated only after returning a cookie the host checks without keeping state, and the join request is at least as long as the host's answer
- `hear` in core/net/serve.pmr stops draining datagrams at a budget, so a flood cannot starve the tick
- Whether traffic is encrypted, and whether a valid player key from a new address may still move a seat, are decided on the owner's word, and the result is built

### Notes
Deferred from M1 on the owner's word (2026-12-20, drive-calls/2026-12-20d).
The host's resilience to one player's failing sends and the ack clamp are held by udp-hardening's harvest.
- s-join (U-QTPFPC4R5OD27VSN) left this unchanged: a join still takes a seat and triggers snapshots before any cookie.
- From the review of U-RIPCNWCRPJXF2LLM (2026-12-24), all by a flood and none by a player: before the first join, datagrams the host refuses fill its scratch, which is freed only after a tick, and it panics after about 2 to 9 million of them; past 64 failing addresses the host writes a line of log for every failed datagram; a seated player who sends about 134 million events pushes the judge's count of them past what a save can hold (read, not run).


## Next
The author adds tests for the budget, the freed scratch and the budget's least value, and brings main in; then merge, record, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The change is written (10399a0, ea14749): a cookie by SipHash-2-4, a seat that moves only by a join that brings one, a budget of 1,024 datagrams a turn, and the three old faults. mise run check passes; 2,000 random datagrams from three unproven ports were never answered with more bytes than they had. The runs against a real host, the floods and the timings are still to come.
- Measured on ea14749 (pushed; results in gpc21:/scratch/agent1/horse-and-sword/scratch/a-join-proves-its-address/out/): no address without a cookie is ever ahead (main sends 16.8 times what it had); floods to 50,000 datagrams a second, 0 late ticks and no seat lost, a player loses up to 13.3 % of theirs (main 10.6 %); a join takes 2.4 ms longer on the loopback and 103 ms at a round trip of 100 ms; a changed port leaves 267 ms of silence (main 166). Both old floods stop main's host and not this one. check, check:traps, smoke, save:resume, net:hash, net:udp and bench:net pass.
- Independent review on the merge with 80689c1: may be merged as it is. The hash equals openssl's SipHash for the test's four values; no answer was longer than its datagram on any path; 8 players and a host stopped for 5 s left 222 datagrams, all read before it went on. check, check:traps, smoke, save:resume, net:udp and net:hash pass. One finding above low, the same on main: strangers can take every seat (its own backlog item).
- Head 042c4b7 (main merged in, three tests added for the budget, the freed scratch and the budget's least value; each fails with its rule taken out): check, smoke, save:resume, net:hash 0x62f4b749f8746e51 and net:udp pass. check:traps failed once on the 10 s limit of the tactical flank test at load 33; that test then passed alone three times, and the whole rerun 289 of 289.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a seat moves only by a join that brings a cookie, not by a key alone (D-ZL3OJD4D4VSXN474; D-UMJTEI2HUZCMKOKL, D-SXE6KA5N5FPAX3WO and D-SZVAEUIP3EZTSXEY corrected)
- [x] backlog: a stranger with an address of their own can take the seats of a host that listens on the internet (B-YFIEEEHJJUOFNF53)
