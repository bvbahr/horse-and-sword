---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - melee.json has a lance weapon whose high and low blows are thrusts, and the horseman's unit carries it
  - The lance rig poses those thrusts; the follow shots show it
---

# task/horseman-lance

## Purpose
The horseman fights with the lance it is drawn with, thrusting high and low

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-XZOR64LJ37IJDHAD The horseman fights with a lance: thrusts high and low

### Why
TODO: the need or problem, and who has it.

### Done-when
- melee.json has a lance weapon whose high and low blows are thrusts, and the horseman's unit carries it
- The lance rig poses those thrusts; the follow shots show it

### Notes
The owner, drive-calls/2026-12-21a-chop-thrust: give the horseman a lance in the rules (it is drawn with one but fights with the sword, so the lance rig chops). Part of s-chop-thrust (U-5JVKJNCUZX2FWDCV), after t-strafe-stance merges, since both change content/battle/melee.json. A sim change: net:hash and saves move. Couched lances are B-3G3MYWJ3FFC35SHS, later.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- melee.json: weapon `lance` offers high=overarm, low=underarm (the spear's kinds: an overarm is stopped by a high guard, an underarm by a low one, as the lance's aims read; a plain `thrust` is stopped by low, so a high thrust would invert the guard). units.json: horseman carries `lance`. Reach 1.6, damage 18, cooldown 1.2 and the global wind-up/release timing are unchanged unit values (the horseman's own, and the weapon holds none), so balance is untouched; the owner judges them.
- poses.json: the lance rig's two blows are re-keyed chop->overarm, thrust->underarm with their existing poses (they already had the spear's overarm and underarm shape); pose_sheet's horse cells name the new kinds. No code, no wire or save change, so no version bump.
- `mise run check` ok; `mise run smoke` ok; `mise run save:resume` ok; `mise run net:hash` ok: tick 1200 hash 0x9cb2276918320d0c (alive 5024), 1 thread and 4 agree.
- Shots under /scratch/agent2/horse-and-sword/U-MYEU3NFGINCCBZB6/shots/: close_lance.png (overarm and underarm, front and side, rest to recovery, plus guards), follow_strike.png and follow_close.png (follow camera on a horseman avatar in a scratch copy of strike_apart; the avatar sits in a packed rank, so the blows read poorly there).
- Merged to main as ba0d21d (2026-12-21) after the lead's review of the content diff and the close shots (gpc21:/scratch/agent2/horse-and-sword/U-MYEU3NFGINCCBZB6/shots/close_lance.png: overarm raises the lance over the head and stabs down, underarm draws back and thrusts level). On merged main: check, smoke, net:hash tick 1200 0x9cb2276918320d0c unchanged (the lance's kinds are stopped by the same guards as the sword's), 1 and 4 threads agree, save:resume 300/300 at 2410012 bytes. The follow-camera shots do not show the blow clearly (backlog); the owner judges the look and the unchanged 1.6 m reach in play.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: a follow-camera scenario for a rider avatar standing clear of its rank, so a lance blow reads in third person

## Log
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
- 2026-12-21 lance weapon, horseman unit and lance rig poses; checks pass
