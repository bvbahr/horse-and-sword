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
awaiting: owner
awaiting_since: 2026-12-21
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
Waiting on the owner: rerun the deb19 host and turd1 client on main and paste both end-of-run reports (end the client by closing its window).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Instrumented (client/felt.pmr with client/felt_test.pmr, client/served.pmr, core/net/serve.pmr, server/main.pmr): a play client's end-of-run report gives, for the whole run and from the clash (the first blow a non-player agent winds up or strikes), frame time against budgets.stall_ms, snapshot waits, snapshots never come and without their first datagram, view starvation in spells, per-block staleness, the host's word on the avatar with the replay length it grew over, the visible per-frame correction against budgets.snap_m, the view clock's snaps and held frames, and why the run ended (a host silent for silence_ms is told apart from starvation). The host's gives, per seat, bytes (game and on the wire), datagrams per snapshot, and the fight datagrams.
- Local run 1 (loopback, llvmpipe, xvfb, 640x360 and 320x180, 5,000 agents, first instrumentation): the clash begins at tick ~1700 of 3409. Frames are 110-125 ms on llvmpipe whatever the window (CPU bound), so frame time says nothing here and arrival gaps are quantised by the frames; 0 starved frames, corrections p99 0.06 m, worst 0.12 m, none over 0.5 m. Host per snapshot: p50 1.4-2.0 KB, p99 4.4-5.7 KB, 34 datagrams p50, 39-40 p99; worst 19,062 B in every run (the join's full state, not the clash).
- Local run 2 (the same, 320x180, 8a9c0b2): clash at tick 1697 of 3409; whole run: frames p50 71.0, p99 172.0, worst 238.0 ms, 1874 of 1875 over 50 ms; 15 snapshot waits of over two frames (p50 110.1, worst 124.6 ms) among 2806 snapshots, 0 never came, 0 without their first datagram; 0 starved spells; block staleness p50 72.6, p99 104.1, worst 160.3 ms, none past 250 ms; prediction miss p50 0.000, p99 0.053, worst 0.116 m over 2806, none over 0.25 m, grown over p50 100, p99 200, worst 267 ms of unseen inputs; visible correction p50 0.000, p99 0.079, worst 0.250 m; view clock 0 held, 0 snapped, correction p99 6.31 ms; decode p50 0.14, p99 0.36 ms. From the clash: the same within 0.01 m and 1 ms (frames p50 71.0, p99 180.4 ms; miss p99 0.057 m). Host seat 0 per snapshot: payload p50 1907, p99 4111, worst 19,062 B; on the wire p50 3167, p99 5103, worst 20,422 B; datagrams p50 34, p99 39, worst 40; 68 fight datagrams, 3,599 B on the wire. The run ended in the host's silence (the server's time was up), and its 51 frames, 5.23 s, were told as the host going quiet, not as starvation.
- bench:net (simulated link, 1 % loss): 0.72 Mbit/s mean per player, worst second 1.0; headers 35-40 % of bytes; no before/after contact split.
- Not yet shown: the owner's deb19 + turd1 run with these lines.
- Merged on main (merge of 889f47c): check 53+74 pass, smoke rc 0, net:hash 0x657a9f6485ec381b at tick 1200 with 1 and 4 threads agreeing (unchanged), save:resume 300/300 at 2430172 bytes. Opus review: 2 high, 6 medium; one fix round (8a9c0b2); verification found 3 new problems from the fixes (silence at a closed window, an always-zero visible-correction count, a hard-coded header size), fixed narrowly in 889f47c and read by the lead.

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
