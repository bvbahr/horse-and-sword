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

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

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
