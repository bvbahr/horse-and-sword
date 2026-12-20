---
phase: execute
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
TODO: the need or problem, and who has it.

### Done-when
- a player can tell their own avatar from the agents around it at every camera distance

### Notes
The own avatar is drawn like any other agent of its unit, so a player cannot pick themselves out (M1's look criterion, slice 10). Found in U-4LC6PAOCZDNK57BQ.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Screenshots of the marks near and far, with two clients on the loopback, then the owner's look at the placeholder colours.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Who holds a seat reaches the client in the first datagram of every snapshot (core/net/header_code.pmr `Players`, protocol version 5): a held-seat byte and each held seat's agent, at most 33 bytes a snapshot. `header_code_test` covers the new worst size and the players' round trip; `messages_test` that every seat the content allows fits a header.
- The colours, one per seat, and the mark's size, tilt, height and least share of the view are content/render/marks.json `player`, read by client/marks.pmr `Player.read`.
- `mise run check` passes (32 tests); `mise run smoke` passes.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 the host names the seats players hold in every snapshot, and the client marks those avatars in their seat's colour
