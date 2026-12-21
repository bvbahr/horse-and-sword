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
- Instrumented (client/felt.pmr with client/felt_test.pmr, client/served.pmr, core/net/serve.pmr, server/main.pmr): a play client's end-of-run report gives, for the whole run and from the clash (the first blow a non-player agent winds up or strikes), frame time against budgets.stall_ms, snapshot waits, snapshots never come and without their first datagram, view starvation in spells, per-block staleness, the host's word on the avatar with the replay length it grew over, the visible per-frame correction against budgets.snap_m, the view clock's snaps and held frames, and why the run ended (a host silent for silence_ms is told apart from starvation). The host's gives, per seat, bytes (game and on the wire), datagrams per snapshot, and the fight datagrams.
- Local run: see the report of the fix round; loopback on llvmpipe cannot show the lag (frames are 110-125 ms, CPU bound).
- bench:net (simulated link, 1 % loss): 0.72 Mbit/s mean per player, worst second 1.0; headers 35-40 % of bytes; no before/after contact split.
- Not yet shown: the owner's deb19 + turd1 run with these lines.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: a client's snapshot arrival is read from its socket once a frame, so its gaps are only as fine as its frames; only waits of over two frames are told apart from polling (client/felt.pmr)
- [ ] learning: a host keeps sending snapshots after it has decided the battle, so only its silence (the run ending in HostSilent) is not starvation
- [ ] backlog: the host report has no bytes-per-snapshot split before and after contact; bench:net has none either
- [ ] backlog: receive timestamps (SO_TIMESTAMP in core/net/c/udp.c and its Windows twin) would make arrival gaps independent of the client's frames
