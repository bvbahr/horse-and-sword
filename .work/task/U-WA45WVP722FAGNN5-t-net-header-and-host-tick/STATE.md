---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - The encoder owns the header's size (worst case and the bench's count both come from it), and the content check and the bench read it from there
  - bench:net runs the server's host tick and command handling (core/net), or the task records why the remaining difference must stay
---

# task/t-net-header-and-host-tick

## Purpose
The snapshot header's size has one owner, and the netcode bench runs the host tick the server runs, so a net fix lands once and the bench measures what is served (support work for M1's playtest and gates)

## Scope
In: the snapshot header's layout and size (core/net), and the host tick the server and the netcode bench both run.
Out: the bench's link, bots and measurements, and the server's sockets, seating and saves, which are not the host tick's.

## Context & constraints
The server and the bench already shared Room; bench:net's bytes, datagrams and late blocks must not change.

### Origin
Promoted from backlog: B-6P7HAYO4LAERVI3V The snapshot header's size is written in three places

### Why
The header's size is written in the encoder (core/net/snapshot.pmr), as `SNAPSHOT_HEADER_BYTES` in core/net/content.pmr (the worst case, which the content check fits blocks against) and as a literal 16 in bench/net/snapshot_run.pmr (the figure the bench counts). They can drift apart without any check noticing, and the bench's header share and the load-time refusal of oversized blocks would then be wrong.

### Done-when
- The encoder owns the header's size (worst case and the bench's count both come from it), and the content check and the bench read it from there
- bench:net runs the server's host tick and command handling, or the remaining difference is recorded with its reason

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Header: both numbers were right and meant different things. 16 bytes (`header_code::FIXED_BYTES`) is what every snapshot datagram carries; 21 more (`AVATAR_BYTES`) ride only in the first datagram of a snapshot, which makes 37 the worst case (`WORST_BYTES`) the content check fits a block's datagram against. The bench counts the fixed part, since the avatar's state is payload, once per snapshot. header_code (a leaf module, since content cannot import snapshot) now writes and reads the header and holds the sizes beside the writer; snapshot_test's hand-built header uses it too, so the layout is written once, not four times.
- Host tick: `Room.advance_and_tell` (the step and the seats' fight datagrams) and `Room.capture_and_snapshot` (core/net/room) are the tick in two halves, so the fights go out before the snapshots are built; serve.pmr sends what they return over the sockets, the bench over its link in the same order. The bench's per-tick result arrays are allocated per tick in its run-long arena, as its datagrams already are; reusing them would need the room to fill caller-owned arrays, which costs the API more than the bench's few small arrays cost the arena. Left apart on purpose: serve's `hear` decodes the command before it books the seat's peer and only then admits it (a malformed datagram must not mark a seat heard), where the bench's admits at once; both use `Room.admit`. The outcome datagram, the handshake framing (`frame_news`, 1 B prefix on every datagram, which the bench's model leaves out of its header count), seating and saves are transport and the host's own.
- The bench now also builds the fight datagrams a tick yields (none in this scenario, as its clients are quiet), so it runs what the server runs.
- `mise run check`, `mise run smoke`, `mise run net:hash` pass (hash 1 thread = 4 threads; tick 1200 0x708fb386dd1c4e29). smoke covers join, play, a signal stop and a save resume; it does not cover a decided battle's outcome datagram, a silent seat's hand-over or a client's fight datagrams, which the room's tick halves return for the host to send as before but which nothing here exercises on sockets.
- `mise run bench:net` before and after (after the review round: bytes, datagrams and far-block lines identical again; eight p50 2.083 ms, p99 9.788, five p50 1.062, p99 1.647, load still ~37 so noise), on gpc21 under load average ~37 (shared CPU, provisional). Byte, datagram, order and far-block lines are identical: 8 players "199082 datagrams, lost 1986, headers (44 B each) 35.1 %", "0 blocks ... later than the far blocks' pace allows: within", orders 108 given 108 shown; five "25261, lost 271, 40.5 %", same far-block line, 16 given 15 shown (the OVER on `five` is as before). Host cost per tick, eight: p50 1.898 -> 2.068 ms, p99 3.211 -> 3.337, worst 10.384 -> 9.204; five: p50 0.953 -> 0.993, p99 1.508 -> 1.467. Noise at this load; lockstep, which is untouched, moved 0.011 -> 0.006 ms p50.

- deb19, quiet (load 0.1-0.5), main 220c2a0 against dcc7ead interleaved twice: eight host cost p50 2.36 -> 2.42 ms, p99 2.77 -> 2.83 ms; five p50 1.13 -> 1.18 ms, p99 1.55 -> 1.58 ms. The 9.8 ms p99 on gpc21 was its load. The small real rise is the fight datagrams the bench now builds as the server does, so the figure is more honest, not slower serving.

## Harvest
- [x] backlog: the bench's header count leaves out the 1 B handshake prefix every served datagram carries (handshake::PREFIX_BYTES), so bench header share is a byte per datagram under the server's.
- [x] backlog: a smoke path for a decided battle's outcome datagram, a silent seat and fight datagrams over sockets.
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Also takes B-LSHSPLRPG76MO7TW (core/net/serve.pmr repeats bench/net/snapshot_run.pmr's tick and command code, so a fix lands twice), dropped into this task
- 2026-12-20 header_code owns the snapshot header's layout and sizes
- 2026-12-20 Room's two tick halves are the one host tick; serve and bench:net both run them
- 2026-12-20 review round: header count measured by `put`, layout test, fights first, read result type
- 2026-12-20 phase execute → finalize
