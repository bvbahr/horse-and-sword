---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
  - 'TODO: person and/or agent'
created: 2026-12-20
success_criteria:
  - A player hosts the co-op battle on a LAN address and another joins it by one command each, and the host prints the command to join it
  - A player can see the controls in the game, read from the bindings the input uses
  - 'Rehearsed on two machines (host on deb19, client on gpc21): the client joins by address to its own seat and the battle plays until one side is beaten'
  - 'Feel and look (owner): M1''s criteria 6 and 7 are called after the owner plays on two machines'
---

# slice/s-playtest

## Purpose
The owner's LAN session on two machines makes M1's feel and look calls; it starts ready to play, rehearsed on two of our hosts, so the owner's time goes to the game

## Scope
In: one command each to host the co-op battle on a LAN address and to join it, optimised; the controls on screen, read from the bindings the input uses; a rehearsal on two of our hosts; the owner's playtest steps
Out: new gameplay, look work beyond the controls text, internet play, the owner's feel and look calls

## Context & constraints
The melee keys are proposed (D-3U5QR3BGKJDHHMYP, D-WOWQJTKSWEBSLYAT) and wait on the owner's feel sheet, so the card shows whatever content/render/controls.json binds and never a copy of it.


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
- 2026-12-20 run:host and run:join host and join the co-op battle, optimised; the host prints the command that joins it
- 2026-12-20 the controls card shows at join and on F1, read from the bindings the input uses, in a placeholder bitmap font of our own
