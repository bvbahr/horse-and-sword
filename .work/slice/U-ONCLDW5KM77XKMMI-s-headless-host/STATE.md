---
phase: finalize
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
- One host tick: core/net/room.pmr holds the transport-free rules (`admit` a command, `advance` the battle, `capture` and say whether a snapshot is due, `snapshot_for` a seat). core/net/serve.pmr's tick, which the client's hosting thread and server/main.pmr both start, and bench/net's simulated-link host all call them and differ only in how datagrams travel.
- Headless host joined on loopback, with the client's `--join-port`:
  `mise run smoke` ends with `server --port 17777 & … xvfb-run client --scenario render_gate --join-port 17777 --frames 60`, which drew 60 frames of the served battle (the client gives up with HostSilent if no whole snapshot comes) and the server logs `server up: crush on port …` and, once ended, `server down: …`; smoke ends it after the client and fails if it died before. `mise run run:server` serves the `crush` hosting on port 7777 until ended.
- Seats: `net_content::Seat.read` is the one reading; Net scenarios, hostings and client/scenario.pmr's Battle.read call it.
- M0 gates on deb19 (i5-7500, load 0.1 to 0.9, release builds of this branch against its parent, same binaries' runs back to back): crush sim p99 1 thread 4.04 ms (parent 4.19), 4 threads 1.19 to 1.23 ms (parent 1.17 to 1.25; one run of each of three outliers at 2.7 and 3.4 ms, on the new binary first in a pair, whose sim code is untouched), digest 0xbc172a22a9f0be45 equal. bench:net snapshot: upload mean 0.939 Mbit/s, host cost p50 2.53 ms p99 3.05 ms (parent 2.51, 3.06), orders shown p99 238 ms, all within; lockstep and udp unchanged. Output: /scratch/agent2/horse-and-sword/U-ONCLDW5KM77XKMMI/bench.out
- After the review round, bench:net on deb19 (load 0.04 to 0.4) gives the same figures as before the refactor, to every digit but timings: snapshot upload mean 0.939 Mbit/s, 203669 datagrams, orders p99 238 ms, host cost p50 2.41 ms p99 2.89 ms (before 2.53, 3.05); lockstep and udp unchanged. Output: /scratch/agent2/horse-and-sword/U-ONCLDW5KM77XKMMI/bench-fix.out
- A server whose port is taken exits 1 with `SocketFailed(op = "open", reason = "bind: Address already in use")`; `--port 70000` and `--seconds -1` are refused at startup.
- `mise run check` passes.

## Harvest
- [x] learning: friction, library: std/log loses lines while threads run: pomar's runtime collects a spawned thread's run of output in a per-thread 4 KB buffer that only the end of a print call empties, and std/log writes through Writer.Stderr.put_str, which never ends one, so main-thread log lines are dropped while the host runs (extends L-GDSGKC43TNDNTCXZ; eprintln is the way)
- [x] backlog: ask pomar upstream that std/log's put end its print call, so log lines survive while threads run
- [x] backlog: the client joins by --join-port on the loopback only, until s-join replaces it with an address
- [x] backlog: smoke never runs the server's clean shutdown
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
- 2026-12-20 finalize: learning folded into L-GDSGKC43TNDNTCXZ; upstream ask noted on B-SW7ZGT6S6AWHW3MX; --join-port's replacement is in M1's slice 5 row; smoke's shutdown is created .work/backlog/B-4UUOYILFTRGWKFWW-run-the-headless-server-s-clean-shutdown-in-smoke.md
- 2026-12-20 phase execute → finalize
