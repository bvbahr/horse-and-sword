---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-20
success_criteria:
  - A malformed snapshot datagram changes nothing in the client's history (B-PCZRM6PDREJRZ775)
  - A snapshot as old as the history ring or older is dropped and leaves newer ticks intact
  - A client owing more acks than one command holds sends a command that fits, and never panics
  - The client applies only datagrams from its host's address and port
  - Tests in pomar test core feed random and cut bytes to the command and snapshot decoders without a panic
  - mise run check passes; the branch is pushed for the integrating session, not merged
---

# slice/udp-hardening

## Purpose
Fix the UDP review's local bugs (2026-12-20): a client crash on many owed acks, history corrupted by a damaged or very late snapshot, and snapshots taken from any sender; and prove the decoders never panic on what the network gives them.

## Scope
In: the snapshot client's `receive` (check before write, refuse ticks the ring no longer holds), the acks one command carries (`take_acks` and the command's counts), the client's source check (client/served.pmr), and decoder tests under core/net.
Out: the rest of the review, harvested as backlog: sorting socket errors into a dropped datagram and a dead socket, dropping cut datagrams in the shim, socket buffer sizes, the `datagram_bytes` cap, the bench counting dropped sends, and the session layer (B-ZKFYLQWY6ML4LXL5, D-UMJTEI2HUZCMKOKL).

## Context & constraints
The owner asked for these fixes on a branch and worktree of their own (udp-hardening), pushed but not merged: another session integrates. Tests stay few (D-D4FZG3W2Q7WUFBOS), but the decoders are what untrusted bytes reach, and a panic there is a crash a stray datagram can cause, so they get one. The wire format is the host and client contract (D-HIF5COZLUTITDA4D): any change to it has to move both ends together. pomar's integer conversions are checked in every build we make, so `u8(n)` over 255 panics.

### Origin
Promoted from backlog: B-PCZRM6PDREJRZ775 Check a snapshot datagram before writing it into history

### Why
snapshot Client.receive (core/net/snapshot.pmr) writes into history before checking reader.failed, so a malformed datagram corrupts an older tick.

## Next
Ready for review on branch udp-hardening, which the owner asked not to merge here: the integrating session reviews and merges it, then finalizes (harvest the three backlog lines) and closes. mise run check passes at the branch head.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- core/net/snapshot_test.pmr: 6 tests pass. Undoing the check-before-write fails test_a_damaged_datagram_leaves_the_history_as_it_was, and undoing the stale-tick check fails test_a_datagram_older_than_the_history_is_dropped (checked by hand, 2026-12-20)
- core/net/uplink_test.pmr: a command round-trips, every cut of it is refused, and 20,000 random, cut and changed commands neither panic the decoder nor the host's Inputs they feed. snapshot_test's fuzz does the same for 20,000 snapshot datagrams, deltas with random bodies included
- mise run net:udp: 23 bytes over real loopback sockets, decoded as sent. mise run smoke: the client draws 60 frames of render_gate from its own host over the loopback, with the source check in place
- mise run bench:net (ad hoc host, a check, not a gate figure): snapshot model 0 agents decoded differently from the host's, 0 datagrams unusable, 108 of 108 orders shown, p99 239 ms within 250; lockstep unchanged

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: sort UDP socket errors into a dropped datagram and a dead socket, so one player's failed send never ends the host (review B3), and have the shim drop a cut datagram rather than pass it on
- [ ] backlog: size SO_RCVBUF and SO_SNDBUF from net.json, cap wire.datagram_bytes at an MTU-safe size, and stop the host report counting sends the socket dropped (review B5)
- [ ] backlog: order ids are u16 on the wire, so the 65536th order panics in put_u16; wrap them or widen the field

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 snapshot client: decodes into a staging buffer before writing history, drops ticks the ring has passed, joins a snapshot's confirmations into runs and caps a command at uplink::ACKS_MOST
- 2026-12-20 client: takes in only datagrams from its host's address and port (udp::same, which the host's seat_of uses too)
