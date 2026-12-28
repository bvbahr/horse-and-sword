---
phase: finalize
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
Finalized and ready to close after post-merge verification passed on `46e6a58a`.

## Evidence
- Owner confirmed bounded multi-snapshot pacing (`accept-bounded-pacing`) on `drive-calls/2026-12-28-eight-seat-burst/eight-seat-burst.ask.json` (2026-12-28T14:16:12Z).
- Commits `05aaf4dd`, `bb4d8f8b` (rebased cleanly onto `134c04b8` preserving `slice/s-two-weapons`), and `98390b5b` (`core/net/serve_test.pmr` loopback greeting-retry fix), merged `--no-ff` onto `main` at `46e6a58a`.
- Independent `astra` verification (`openai-codex/gpt-6.3-astra`, pane `%91`): `VERDICT: APPROVE` (greeting-retry Medium RESOLVED, `s-two-weapons` rebase PASS, 0 High, 0 Medium, 1 Low cumulative `report.no_room` test sensitivity note harvested to `B-47SXBXL5IVTIL2VF`).
- Post-merge verification on `main` (`46e6a58a`, log `gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/postmerge-eight-seat-burst.log`):
  - Cross-OS `pomar check . --os linux/macos/windows --deny-warnings`: exit 0.
  - `./toolchain/check-line-starts.sh` and `reuse lint --quiet`: exit 0.
  - `mise run check`: exit 0 (`dp check` `ok (1 root)`; `core` 376/376, `client` 270/270, `server` 2/2, `dev` 3/3, `bench/*` 9/9).
  - `mise run check:traps`: exit 0 (`core` 376/376 debug with memory traps).
  - `mise run net:hash`: exit 0 (1T == 4T exact; tick 3600 `0x556aa9448a79741c`, `ai 0x9b34fba64ea0ecc`, unchanged).
  - `mise run net:udp`: exit 0 (all 7 UDP checks passed).
  - `mise run save:resume`: exit 0 (all 4 scenarios 300/300 ticks exact, identical final save bytes).
  - `mise run smoke`: exit 0 (`220.75s`, `0 unsent, 0 for want of room`, `smoke-resume` passed).

## Harvest
- [x] decision: Bounded multi-snapshot pacing (64 datagrams/snapshot, round-robin lead-first with nearby and oldest-deferred priority, OS default socket buffers) for 8-seat full-battle snapshot bursts (owner-approved on 2026-12-28-eight-seat-burst) — `D-7XUWLCTCPDKEK57L`
- [x] backlog: Tighten `serve_test.pmr` post-greeting `report.no_room` sensitivity and pre-existing 100-refusal burst loop — `B-47SXBXL5IVTIL2VF`
