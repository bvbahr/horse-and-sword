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
  - A snapshot further ahead of the newest than the silence the client waits out is dropped, and only a snapshot at or past the newest counts the host as heard, so a host begun again ends in silence
  - A datagram from an address other than the host's is dropped, and the first is logged with both addresses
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
Ready for review on branch udp-hardening, which the owner asked not to merge here: the integrating session reviews and merges it, then finalizes (harvest the backlog lines) and closes. The branch cites B-ZKFYLQWY6ML4LXL5 and D-UMJTEI2HUZCMKOKL, which exist on net-session-backlog: merge that first. mise run check, smoke and dp check pass at the branch head.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- mise run check: 16 tests pass (2026-12-20). core/net/snapshot_test.pmr: a damaged datagram, a tick beyond snapshot.silence_ms of ticks ahead, a host begun again (ticks a whole history behind the newest) and a tick as old as the ring leave the history as it was and the next tick of the host's is taken; owed confirmations fit one command, every one sent input_redundancy times; 20,000 random, cut and changed snapshot datagrams, deltas with random bodies included, never panic the client
- core/net/room_test.pmr: every cut of a command is refused; 20,000 random, cut and changed commands never panic the decoder nor the room's admit (inputs, acknowledge, may_order) and advance they feed, over the shipped crush battle. The tests' net settings are content/net/net.json read by core/net/fixture.pmr
- host begun again on the client's port (ad hoc, scratch U-XQ27E345DQWXPVL2/restart.sh, server killed, a second started on its port): the client ends with `error: HostSilent(waited_s = 5.0)` 5 s after the kill, 13 s into the run. The second host never sends to it, since the client says nothing more once it has nothing owed, so the ticks-behind-newest half is the unit test's
- a datagram from another port (ad hoc, scratch foreign.sh, three sent to the client's port): one stderr line, `client: dropping datagrams from 127.0.0.1:55982, which is not the host joined at 127.0.0.1:17782; later ones are dropped unlogged`; the client ran its 600 frames and exited 0
- mise run net:udp: 23 bytes over real loopback sockets, decoded as sent. mise run smoke passes: the client draws 60 frames of render_gate from its own host over the loopback and from a separate server process, with the source check in place
- mise run bench:net (ad hoc host, a check, not a gate figure): snapshot model 0 agents decoded differently from the host's, 0 datagrams unusable, 108 of 108 orders shown, p99 239 ms within 250; lockstep unchanged (108 of 108, p99 239 ms)

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: sort UDP socket errors into a dropped datagram and a dead socket, so one player's failed send never ends the host (review B3), and have the shim drop a cut datagram rather than pass it on
- [ ] backlog: size SO_RCVBUF and SO_SNDBUF from net.json, cap wire.datagram_bytes at an MTU-safe size, and stop the host report counting sends the socket dropped (review B5)
- [ ] backlog: bind the host to the address clients join, so a multi-address machine or a NAT never answers from another source (review 2026-12-20, slice 5's); until then the client logs the mismatch once
- [ ] backlog: the host never stops serving the others because one player's sends fail: part of the socket-error sorting above, moved here from the owner's session item (net-session-backlog), which no longer holds it
- [ ] backlog: the host's ack clamp (acknowledge limits a confirmation's blocks to the book) belongs to this unit's harvest as well, the session item no longer holding it
- [ ] backlog: order ids are u16 on the wire, so the 65536th order panics in put_u16; wrap them or widen the field

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 snapshot client: decodes into a staging buffer before writing history, drops ticks the ring has passed, joins a snapshot's confirmations into runs and caps a command at uplink::ACKS_MOST
- 2026-12-20 client: takes in only datagrams from its host's address and port (udp::same, which the host's seat_of uses too)
- 2026-12-20 review fixes: the client refuses a snapshot more than snapshot.silence_ms of ticks ahead of the newest (silence_ms, a new net.json value, also is how long the client waits on a silent host, in place of the constant in client/main.pmr), counts the host heard only on a snapshot at or past the newest, and logs the first datagram from another address with both; tests cut to D-D4FZG3W2Q7WUFBOS, the host fuzz moved to room_test and reaching acknowledge and may_order, net settings from net.json
