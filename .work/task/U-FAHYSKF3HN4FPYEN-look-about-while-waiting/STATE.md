---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - While the host does not answer the view still turns, tilts and zooms with the mouse, in first and third person and from the free camera, and nothing else the player presses reaches the host
  - Escape still closes as the line says, and a battle that comes back goes on as before, with the view where the player left it
---

# task/look-about-while-waiting

## Purpose
A player who waits for a silent host sits before a picture that does not move and believes the game has hung, though the camera is their own and asks nothing of the host.

## Scope
In: the camera while the host does not answer
Out: the line's words (question host-line on drive-calls/2026-12-26f-on-the-screen), a screen over the battle, which holds the camera as before

## Context & constraints
What is asked of the host stays unsaid while it is silent, so that asks do not pile up (U-4I3AR7FZQBAXAXVV). Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-look-about.md.

### Origin
Promoted from backlog: B-QRZ3QMV63B2HD7A3 A player who waits for a silent host can still look about

### Why
A player who waits for a host that does not answer cannot look about them: from 5 s on the client drops what they ask of the host, and the camera with it (`client/controls.pmr#aside`). Nor does the line say that what they press does nothing.

### Done-when
- The view still turns while the host does not answer, or the owner has seen the wait and does not mind

### Notes
- From the last review of U-4I3AR7FZQBAXAXVV (2026-12-26).


## Next
Merged; closing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 5a63f1c, by its author (raw output gpc21:/scratch/agent1/horse-and-sword/scratch/look-about/): with the host stopped for 8 s, on foot and mounted, the view turns, tilts and switches and a flying camera flies, where main stays still; past 5 s the client sends the avatar standing with one facing, no order, event, stance or join ask, as main does; Escape closes 0.6 s after the key. Missed: a rider's standing horse pivots to the look once the host is back, 180 degrees in 2 s. check, smoke, save:resume pass, net:hash unchanged.
- 5a63f1c merged with main a3ee9ea, by an independent reviewer (gpc21:/scratch/agent1/horse-and-sword/scratch/look-about-review/): check and smoke pass, net:hash 0x62f4b749f8746e51; past 5 s of silence the client's commands carry no step, the facing from before, no order or stance; in a second silence the facing of the first's end; a rider who stood turns to the look in about 1 s for 90 degrees, his place unchanged. Nothing above low; what is left is in B-WUXBNCQX4YML3ZIQ. Not seen by the reviewer: first person, the free camera, the return on foot (the author's pictures and logs).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: in first person a rider who looks back sees his own white collar fill the lower third of the view, with a living host too while he rides on; belongs to B-6MMXGWCM22E2MNNM
