---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - A player who confirms nothing is sent no more in any second than the upload budget allows, and until their seat lapses never so many datagrams that they could fill half the send buffer
  - A player whose link comes back, or who joins, sees the whole battle no more than 250 ms later than today, the time a client carries on without news
---

# task/quiet-player-upload

## Purpose
The host answers a player's silence by sending them twenty times as much. In the playtest's wireless home network the air is shared, so a player who walks out of range must not cost the others theirs.

## Scope
In: how often the host sends a player state they have not confirmed, whole.
Out: a socket per player; a larger send buffer, which the kernel caps at its default.

## Context & constraints
Promoted from B-JJHPTYT3QZEAPNKI (from the review of U-EHSD2YBZNCPZTYHJ). After about 2.1 s without a confirmation the baselines are gone from the history and every snapshot goes out whole: 400 to 420 datagrams a second in place of 20, by estimate 3.8 Mbit/s against the budget's 3.0. It lasts until the seat lapses, about 1 s when nothing gets through and up to 6 s when only the way to the player is dead. What it does on a real wireless network nobody has measured. Where the host cannot resolve the player's address, those datagrams fill the one socket's send buffer, and the others get no snapshots for about 0.9 s.

A join is the same case: its first snapshots stand alone until the first confirmation is back, and must not become slower. The wire does not change. The rig is gpc21:/scratch/agent1/horse-and-sword/scratch/bad-link-review (lan.py, bounds.txt): host and three clients on one bridge.

## Next
Merged and harvested; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on quiet-upload 8b22e16. A player who is cut off costs 5 to 8 datagrams a second in place of 400 to 420, and the others' longest gap falls from 0.9 s to 0.08 s where the host cannot resolve that player's address.
- The independent review (8b22e16) stops the merge: after a cut of 0.3 to 1 s what is near the player comes back up to 330 ms later than on main, and more blows at the avatar are never told: 4 % where main tells all through short uplink bursts, up to a third where the uplink fails for about a second. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/quiet-upload-review.
- The fix round, ddbed07 (pushed, 2026-12-25), the author's figures, not yet looked at. After a cut every near block is newer 110 to 240 ms later than on main at p99 (bound 250 met, aim 125 not: a try is confirmed and waits for a snapshot, 130 ms at p50). Untold blows of 3442, main and now: downlink bursts 350 and 230, both ways 350 and 195, down only 1 s 1461 and 310, down only 300 ms 268 and 270, both at 267 with loss and jitter off. Most held for a cut player 66,688 to 78,848 B of 212,992 (main all of it), 155,968 if the address is lost as he confirms; nothing refused; the others' longest gap 96 to 140 ms (main 84 to 2054), 151 once against a bound of 150. Open: a host that lags and catches up sends a well player 402,752 B in 283 ms (main 255,168), covered by no harness; near blocks older than 250 ms more of the time (up only 1 s: 0 to 31 %). check, net:hash as its base, save:resume and smoke pass; main's client plays on the new host.
- The one look at the fixes (ddbed07, 2026-12-25): near blocks after a cut and the untold blows hold (p99 at most 210 ms after main; never more untold than main), held news is bounded, saved and told to the right soldier, the named breaks fail. One medium finding stays: a host stall of 220 ms or more puts every player out of reach at once, since the ticks it makes up outrun the confirmations; at 450 ms near blocks are older than 250 ms in 4.65 % of frames (main 1.42) and 46,080 B go in one snapshot (main 16,128), with eight seats by reckoning over the send buffer. Tried cure: a tick played late to make one up does not count toward a silence; all stalls then as main. A join is as on main (86,528 to 129,280 B there, 120,768 here), so no call for the owner. Low: nothing holds take_over_s above the client's NEWS_S; no test holds a joiner's silence counted from the join. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/quiet-upload-review/ (bounds-2.txt, air2-*.txt).
- The owner on drive-calls/2026-12-25i-dropped-link (2026-12-25): one more round, yes; that the fight stands still for a player whose way to the host alone fails, accepted.
- The last round, 9edf683 with main f22e676 in it, merged 2026-12-26. A tick that makes up for a hold-up of the host counts toward no one's silence: with stalls of 150, 220, 300 and 450 ms near blocks are older than 250 ms in 0 to 1.42 % of the frames, as on main, and the most one snapshot takes is main's (12,480 to 16,128 B; 46,080 before the round). Nobody falls out of reach. On a real host stopped 450 ms ten times: 3,264 B, as on main. Checked by the lead: the rule excuses no more ticks than the hold-up lasted, and a host that stays behind has none. take_over_s is held above how long a blow is shown as new; a joiner's silence counts from the join.
- Both criteria hold, but for one moment: a silent player gets 5 to 8 datagrams a second (400 to 420 before) and what is held for them stays under half the buffer, unless their address stops resolving in the instant they are heard again and owed everything; then 155,968 of 212,992 B are held once, and nothing was refused (B-PMPGWOC6IUSHEMTB). After every cut the near blocks are back at most 210 ms later than before, at p99. net:hash is main's (0x62f4b749f8746e51), save:resume 300 of 300 ticks, smoke passes, the upload is within 3.0 Mbit/s; bench:net's orders are over by 1 ms on main and here alike. mise run check passes in the merge's hook.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a player is sent state only while they confirm it, and what goes out while they do not (D-VLJP2HYTE7DP36G7)
- [x] learning: the kernel charges 2304 bytes for a full datagram, so 46 fill half the default send buffer; and a measure over every block hides how late what is near comes back (L-MCRDVDHHBKRDJ7NF)
- [x] backlog: the host asks for a larger send buffer, cf. D-SZVAEUIP3EZTSXEY (B-PMPGWOC6IUSHEMTB)
- [x] backlog: a take-over test close to its time limit (B-UXWYHGG72VPYYI2K)
