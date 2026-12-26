---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - An avatar whose player has not been heard for longer than a loss of datagrams explains stands, well before the AI takes the seat
  - Under the loss and jitter of `bench:net` an avatar halts no oftener than today
---

# task/a-cut-off-avatar-stands

## Purpose
A player whose link drops while they run goes on blind for 3 s on the host and may wake among the enemy.

## Scope
In: the avatar stands on the host once no input has come for longer than a loss of datagrams explains; the cause of the jump of a player who stood still
Out: what the AI does with the seat, the client's line about a silent host

## Context & constraints
The client's own avatar already stands after `extrapolation_ms` of silence (D-X7UDGXGBNMTM4BTB). Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-cut-off-avatar.md.

### Origin
Promoted from backlog: B-443U5V5DZOIJNMS3 An avatar whose player is cut off runs on blind for three seconds

### Why
A player whose link drops while they run goes on running blind for 3 s on the host: it repeats their last input until the seat falls silent (`seat_silence_ms`). When the link is back they find their avatar about 9 m on, perhaps among the enemy, or dead.

### Done-when
- An avatar whose player has not been heard for longer than a loss of datagrams explains stands, well before the AI takes the seat
- Under the loss and jitter of `bench:net` an avatar halts no oftener than today

### Notes
- From the last review of U-4I3AR7FZQBAXAXVV (2026-12-26): `core/net/uplink.pmr#take` repeats the input, `halt` stops the avatar when the AI gets the seat. The client's own avatar already stands after `extrapolation_ms`, so the two would agree.
- The reviewer's trial with a player who stood still during an 8 s cut also jumped, 4.62 m, and no one has found why.


## Next
Merged; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Merged from 6196127 (2026-12-26). Bounds, tools and logs: gpc21:/scratch/agent1/horse-and-sword/scratch/cut-off-avatar/. The avatar stands after 7 ticks (233 ms) without an input, by the extrapolation_ms the client goes by; at 1 % loss that takes six commands lost in a row, about once in 1000 years. bench:net halts none and its avatar figures equal main's. A link cut for 8 s: a runner goes 1.07 to 1.31 m on the host (main 11.03, bound 1.55) and does not jump on the screen (main 9.72); a rider 4.44 m (main 24.94, bound 5.2).
- The jump of a player who stands is his own marching company shoving him, with the link whole as with it cut (5.13 and 4.80 m in 8 s); with room_m 1.4 it is gone in the trials. So it is left to s-weapon-lengths.
- check 280-odd and the rest, net:hash as main's, save:resume, smoke and check:traps pass on 6196127. Independent review (Claude Fable): merge as it is, nothing above low. By its trials a guard stays up through a cut and a blow let go in it gets its verdict. The one bound missed, 0.42 m of setback against 0.36 after a hold-up of the host at 200 ms, lies within main's own spread (0.00 to 0.92). Not tried: loss in bursts.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
