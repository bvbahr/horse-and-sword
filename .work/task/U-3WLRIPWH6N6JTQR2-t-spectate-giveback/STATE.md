---
phase: finalize
parent: U-YJ6CNRIV5QN6V5WU
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A scripted run that asks to give a soldier up fails unless the host released one (taken, then released) by the end; render_gate_spectate shows it
  - check and smoke pass
---

# task/t-spectate-giveback

## Purpose
smoke proves a fallen player's soldier is given back, not only that a kept one is caught

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- The requirement keys on the script's ask: once a run chose a soldier (free camera off after flying) and then asked for the free camera again, it fails `SoldierNeverTaken` if the host never gave the player a soldier and `SoldierNotReleased` if it never gave it back. `render_gate_spectate` is unchanged: taken at 11.0 s (agent 25), given back at 12.0 s (agent 0) on the seeded battle, 4 s before the 16 s script ends, for a round trip well under 0.1 s.
- Proof both fire (restored after): with the stance forced to watching, no soldier was taken, and smoke failed `SoldierNeverTaken`; with the stance never sent and `SoldierKept`'s limit raised, a soldier was taken and kept, and smoke failed `SoldierNotReleased(agent = 51)`. `mise run check` and `mise run smoke` pass restored.
- Merged; check and smoke pass on merged main (gpc21:/scratch/agent2/horse-and-sword/U-3WLRIPWH6N6JTQR2-merged.log).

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
- 2026-12-20 phase execute → finalize
