---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A play run's end-of-run report says, for the clash and for the whole run, the client's frame time spread, how late snapshots arrived and how often the view ran out of them, and how far the host's word moved the predicted avatar
  - The host's end-of-run report says the bytes and datagrams per snapshot to each player, p50, p99 and worst
  - The cause of the owner's lag and rubberbanding at the clash on deb19 + turd1 is named from those numbers
  - The cause is fixed, or the fix is scoped with the owner
---

# task/t-clash-lag

## Purpose
TODO: why this unit exists, in one or two sentences.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Instrument the client and host reports (Sonnet coder), then the owner reruns deb19 host + turd1 client

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Instrumented (client/felt.pmr, core/net/serve.pmr, server/main.pmr): a play client's end-of-run report now gives, for the whole run and from the clash (the first blow any agent but the player's winds up), frame time, snapshot gap, view starvation and prediction correction; the host's gives bytes and datagrams per snapshot per seat.
- Local run (loopback, llvmpipe, xvfb, 640x360 and 320x180, 5,000 agents): the clash begins at tick ~1700 of 3409. Frames are 110-125 ms on llvmpipe whatever the window (CPU bound), so frame time says nothing here and arrival gaps are quantised by the frames; 0 starved frames, corrections p99 0.06 m, worst 0.12 m, none over 0.5 m. Host per snapshot: p50 1.4-2.0 KB, p99 4.4-5.7 KB, 34 datagrams p50, 39-40 p99; worst 19,062 B in every run (the join's full state, not the clash).
- bench:net (simulated link, 1 % loss): 0.72 Mbit/s mean per player, worst second 1.0; headers 35-40 % of bytes; it reports no before/after contact split.
- Not yet shown: the owner's deb19 + turd1 run with these lines.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: a client's snapshot arrival is read from its socket once a frame, so its gaps are only as fine as its frames; read the gap beside the frame time (client/felt.pmr)
- [ ] learning: a host that has decided its battle sends no snapshots, so a view past the newest snapshot after the outcome is not starvation (client/served.pmr take)
- [ ] backlog: the host report has no bytes-per-snapshot split before and after contact; bench:net has none either
