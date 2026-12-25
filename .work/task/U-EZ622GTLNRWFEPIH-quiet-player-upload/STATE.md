---
phase: execute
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
The author's one fix round, brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-quiet-upload-fix.md, then one look at the fixes and the merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on quiet-upload 8b22e16. A player who is cut off costs 5 to 8 datagrams a second in place of 400 to 420, and the others' longest gap falls from 0.9 s to 0.08 s where the host cannot resolve that player's address.
- The independent review (8b22e16) stops the merge: after a cut of 0.3 to 1 s what is near the player comes back up to 330 ms later than on main, and more blows at the avatar are never told: 4 % where main tells all through short uplink bursts, up to a third where the uplink fails for about a second. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/quiet-upload-review.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a player is sent state only while they confirm it, and what goes out while they do not
- [ ] learning: the kernel charges 2304 bytes for a full datagram, so 46 fill half the default send buffer; and a measure over every block hides how late what is near comes back
- [ ] backlog: the host asks for a larger send buffer, cf. D-SZVAEUIP3EZTSXEY
