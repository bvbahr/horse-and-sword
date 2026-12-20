---
phase: finalize
parent: U-IHCBWQMH5KNNSSZY
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - a player can tell their own avatar from the agents around it at every camera distance
  - Each avatar a player holds carries a mark above it in that player's own colour, at every camera distance; an avatar the AI holds carries none
  - The colours, one per seat, and the mark's shape and size are render content (marks.json)
  - The render gate and check still pass
---

# task/t-avatar-mark

## Purpose
Lets a player find their own avatar, and the other players', at placeholder art: M1's look criterion, as the owner chose on the playtest sheet (D-L4D3JETRYKL32WPX)

## Scope
In: the mark over players' avatars, its colours per seat, and the client knowing which seats a player holds.
Out: marks on troops (the owner declined them), the art branch's banners and avatar looks (B-N5THL6FE6AJ4QXBA).

## Context & constraints
The other marks (selection plates, order flags, the result banner) are drawn by client/marks.pmr from content/render/marks.json. Synthetic markers are kept to the fewest (D-L4D3JETRYKL32WPX).

### Origin
Promoted from backlog: B-3YPGSGD7GCQGAOXY Give the own avatar a look of its own

### Why
The owner played the co-op battle and could not find their own avatar among the soldiers. Markers break the diegetic feel the game must keep, but in multiplayer a player must find their own avatar and the other players'; a colour per player, not per side, tells players apart (D-L4D3JETRYKL32WPX).

### Done-when
- a player can tell their own avatar from the agents around it at every camera distance

### Notes
The own avatar is drawn like any other agent of its unit, so a player cannot pick themselves out (M1's look criterion, slice 10). Found in U-4LC6PAOCZDNK57BQ.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
The owner's look at the placeholder colours and the mark's size and height (screenshots under $HAS_BUILD/U-XQ3TSCUAXBXYOJSN/shots), then finalize.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Who holds a seat reaches the client in the first datagram of every snapshot (core/net/header_code.pmr `Players`, protocol version 5): a held-seat byte and each held seat's agent, at most 33 bytes a snapshot. `header_code_test` covers the new worst size, that every seat has a bit of the held byte, and the players' round trip. The header's seat count and the net content's player count are the battle content's `SEATS_MOST`.
- The colours, one per seat, and the mark's size, tilt, height and least share of the view are content/render/marks.json `player`, read by client/marks.pmr `Player.read`.
- `mise run check` passes (32 tests); `mise run smoke` passes; both again after the review's fixes.
- Two clients on a loopback `--hosting coop` server, shots in $HAS_BUILD/U-XQ3TSCUAXBXYOJSN/shots: each client shows its own mark and the other player's, seat 0 cyan and seat 1 rose, from the start zoom to the farthest; the six formations the AI holds carry none. At the closest zoom, over the shoulder, the own mark is above the top of the view: the criterion's "every camera distance" is not met there, and whether it must be is the owner's call (Harvest).
- A thin diamond (size_m depth 0.2) read dark and small at the far zoom, its face turned from the sun; a cube rolled 45° at least 3 % of the view's height reads at every zoom shot.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: who holds which seat rides in the snapshot header's lead datagram, not in a message of its own, so a client knows the players as soon as it knows the battle
- [x] backlog: owner call: at the closest zoom the own mark is above the top of the view; lower it there, or accept that over the shoulder the avatar needs no mark
- [x] backlog: draw the marks unlit, so a face turned from the sun does not read dark
- [x] learning: killing `xvfb-run` leaves its Xvfb running; kill the Xvfb too

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 the host names the seats players hold in every snapshot, and the client marks those avatars in their seat's colour
- 2026-12-20 the mark is a cube rolled 45°, at least 3 % of the view's height, after screenshots near and far with two players
- 2026-12-20 review fixes: the marks come from the views as they are taken, the seat counts derive from the battle content's, any number of colours at least the seats', the least share measured to the mark's centre
- 2026-12-20 phase execute → finalize
