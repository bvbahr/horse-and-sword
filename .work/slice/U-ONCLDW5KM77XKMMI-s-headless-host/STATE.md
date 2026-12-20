---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - One host tick function serves the battle; the client hosting and the server binary both call it, with no second copy
  - The server binary hosts a battle headless from a scenario (mise run run:server), and a client joins it on loopback
  - Seats are read in one place, not in both client/scenario.pmr and core/net/content.pmr (B-K7B54ASS7H4JDQNL)
---

# slice/s-headless-host

## Purpose
One host tick function shared by the client's host and a headless server, so a dedicated host is the same code as the single-player one

## Scope
In: the host's tick as one function the client's hosting thread and the server binary share; the server hosting a battle headless; seats read in one place.
Out: joining a remote host by address (s-join), seats owning formations (s-own-troops), re-seating from a save (s-battle-save).

## Context & constraints
The host already was one function (core/net/serve) that the client ran on a thread; the server binary was a stub.
Seats are the single type net_content::Seat, read by Seat.read, which later slices extend.

### Origin
Promoted from backlog: B-7JEEE67RCQB3NN44 Run core/net/serve headless in the server binary

### Why
So a dedicated host is the same code as the single-player one.

### Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

### Notes
A server's seats and battle come from a hosting under content/net/hosts/, since the render scenario that names the
client's own seat is the client's. The client joins a running host with --join-port, the loopback only: s-join
replaces that with an address.


## Next
Review, then integrate.
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- One host tick: core/net/serve.pmr's `tick(room, …)` is the only tick; the client's hosting thread and server/main.pmr both start `serve::serve`. bench/net's simulated-link host still has its own loop around the same session::step, as it is driven by a simulated clock and link, not sockets.
- Headless host joined on loopback, with the client's `--join-port`:
  `mise run smoke` ends with `server --port 17777 --seconds 20 & … xvfb-run client --scenario render_gate --join-port 17777 --frames 60`, which drew 60 frames of the served battle (the client gives up with HostSilent if no whole snapshot comes) and the server logged `server down: 585 ticks, 0 late, 12764 datagrams, 6835887 bytes`. `mise run run:server` serves the `crush` hosting on port 7777 until ended.
- Seats: `net_content::Seat.read` is the one reading; Net scenarios, hostings and client/scenario.pmr's Battle.read call it.
- M0 gates on deb19 (i5-7500, load 0.1 to 0.9, release builds of this branch against its parent, same binaries' runs back to back): crush sim p99 1 thread 4.04 ms (parent 4.19), 4 threads 1.19 to 1.23 ms (parent 1.17 to 1.25; one run of each of three outliers at 2.7 and 3.4 ms, on the new binary first in a pair, whose sim code is untouched), digest 0xbc172a22a9f0be45 equal. bench:net snapshot: upload mean 0.939 Mbit/s, host cost p50 2.53 ms p99 3.05 ms (parent 2.51, 3.06), orders shown p99 238 ms, all within; lockstep and udp unchanged. Output: /scratch/agent2/horse-and-sword/U-ONCLDW5KM77XKMMI/bench.out
- `mise run check` passes.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 absorbs B-K7B54ASS7H4JDQNL (read a seat in one place)
- 2026-12-20 headless host, shared tick and one seat reading built; gates held
