---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - 'With eight seats and everyone owed the whole battle at once, snapshot bursts stay bounded (64 datagrams/snapshot, OS default socket buffers per D-SZVAEUIP3EZTSXEY) with zero send starvation: every seat gets lead state and nearby blocks promptly, and deferred or NoRoom-refused blocks remain eligible and drain across subsequent snapshots oldest-first without waiting for another acknowledgement while the seat stays in reach (owner-approved on drive-calls/2026-12-28-eight-seat-burst)'
  - Snapshot datagrams are interleaved across seats (lead datagrams first, rotating starting seat across snapshots) and blocks carried by NoRoom-refused or deferred datagrams are never marked sent_at, so refused or deferred blocks automatically stay due for subsequent snapshots without extra RTT stalls while keeping OS default socket buffers (D-SZVAEUIP3EZTSXEY)
  - Automated tests in core/net/snapshot_test.pmr and core/net/serve_test.pmr verify 8-seat simultaneous full-battle convergence under real loopback (allowing greeting retries before synchronizing the battle burst) and under NoRoom pressure (refused blocks sent on the next snapshot and bounded multi-snapshot convergence for all 8 seats, near blocks prioritized/fair across seats), with cross-OS pomar check and all 6 mise gates including net:udp passing
---

# task/eight-seat-snapshot-send-burst

## Purpose
Prevent an 8-seat simultaneous full-battle snapshot burst from overflowing the shared UDP send buffer and stalling late seats: interleave snapshot datagrams fairly across seats (lead datagrams first, rotating seat order) and ensure any blocks in `NoRoom`-refused or deferred datagrams stay unsent and go out automatically on the very next snapshot while keeping OS default socket buffers (`D-SZVAEUIP3EZTSXEY`).

## Scope
In:
- `core/net/snapshot.pmr`, `core/net/room.pmr`, `core/net/serve.pmr` (and unit tests `core/net/snapshot_test.pmr`, `core/net/serve_test.pmr`):
  - Track which blocks each encoded snapshot datagram carries so `NoRoom`-refused or deferred datagrams do NOT advance `sent_at[block]` to the current tick (and explicitly mark those blocks due on the very next snapshot regardless of `baseline` / `far_every` / `book.confirmed`).
  - Interleave snapshot datagrams round-robin across seats in `serve.pmr#send_all` (sending every seat's lead datagram first and rotating the starting seat across snapshots) and handle `NoRoom` cleanly without hammering a full send buffer or inflating host tick time (and pace/cap per-snapshot full-battle burst if measurements show Linux loopback `NoRoom`, without slowing single-player join or normal delta snapshots).
  - Automated regression tests proving 8-seat simultaneous full-battle delivery under real loopback UDP and under explicit `NoRoom` pressure (verifying every refused/deferred block goes out on the very next snapshot, all 8 seats receive the full battle, and no seat is starved).
Out: changing OS socket buffer sizes (`D-SZVAEUIP3EZTSXEY` forbids raising `SO_SNDBUF`/`SO_RCVBUF`), changing wire/handshake `VERSION` (`24`), changing save `VERSION` (`26`), touching `client/choices*` (owned concurrently by Slot 2 `U-MJA2NF35WMQF3ONK`), or M3 ranged/missile features.

## Context & constraints
- Independent M2 task promoted from `B-PMPGWOC6IUSHEMTB` under `milestone/m2-readable-melee` (`U-YYHEYD4N4Z4PVPFX`).
- Must honor `D-SZVAEUIP3EZTSXEY` (keep OS default socket buffers), `D-VLJP2HYTE7DP36G7` (send full battle only while confirmed), `D-RJJ52LDH4DR5Q72R` (seat map in lead datagram), `L-MCRDVDHHBKRDJ7NF` (kernel charges ~2304 B per full datagram in send buffer; judge delivery near player too), `L-KG56OUPDLLP5ZGE4` (per-receiver pacing, test arrival not just decode), and `L-YYRJK6VZKI2EWSJG`.
- Check `core/net/agent_code.pmr#put_tag` and `core/net/snapshot.pmr#Arrival.blocks` ascending-block invariant before considering any block-ordering change.

### Origin
Promoted from backlog: B-PMPGWOC6IUSHEMTB A host with eight seats can send everyone the whole battle at once

### Why
All players of a host share one send buffer. With eight seats, a moment at which everyone is owed the whole battle, a join on top of a hold-up of the host say, can fill it, and what the kernel refuses then is lost for whoever comes last.

### Done-when
- With eight seats and everyone owed the whole battle at once, no send is refused, or what is refused goes out with the next snapshot

### Notes
From the reviews of U-EZ622GTLNRWFEPIH (2026-12-25). Never seen, only reckoned: the most one player's snapshot takes is 12,480 to 16,128 bytes of the 212,992 after a hold-up, and a join 120,768. D-SZVAEUIP3EZTSXEY keeps the sockets at the system's buffers for the sake of what is received; the send side was not measured there. The other way is to spread the sends over the tick.


## Next
Owner answered `drive-calls/2026-12-28-eight-seat-burst/eight-seat-burst.ask.json` (`burst-delivery-guarantee: accept-bounded-pacing`, 2026-12-28T14:16:12Z). On branch `eight-seat-snapshot-send-burst` (`39b5b7e` in `gpc21:/scratch/agent1/horse-and-sword/eight-seat-snapshot-send-burst`), fix the 1 remaining `astra` Verification Pass 1 Medium in `core/net/serve_test.pmr:614-618` (allow loopback greeting retries under `NoRoom` before synchronizing the 8-seat battle burst), rerun checks including `net:udp`, get independent `astra` verification on the fix, and merge to `main`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Owner confirmed bounded multi-snapshot pacing (`accept-bounded-pacing`) on `drive-calls/2026-12-28-eight-seat-burst/eight-seat-burst.ask.json` (2026-12-28T14:16:12Z).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: Bounded multi-snapshot pacing (64 datagrams/snapshot, round-robin lead-first with nearby and oldest-deferred priority, OS default socket buffers) for 8-seat full-battle snapshot bursts (owner-approved on 2026-12-28-eight-seat-burst)
