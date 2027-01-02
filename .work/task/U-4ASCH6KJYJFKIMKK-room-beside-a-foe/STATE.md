---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - The room is asked for the time he gets there, or not asked, whichever is simpler and does no worse in battles
  - In battles with sword riders, enough of them that a tenth fewer blows home would show, riders strike home no less often than on main and fall no more often, by more than two standard errors
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/room-beside-a-foe

## Purpose
A rider with a sword passes a foe on the side he strikes on, unless a comrade is in his way there. The rule that looks for the comrade is wrong about a third of the time, so it either gets better or goes.

## Scope
In: whether and how `takes_on_right` in `core/battle/sim.pmr` asks for room, and its tests.
Out: a foe who is to one side already keeps that side (the owner, 2026-12-30); lancers; the line he charges along and his speed.

## Context & constraints
- The simpler way is taken unless it does worse: a rule that is wrong a third of the time may be worth nothing. No rule is less code and less work in every tick of a charge.
- D-A3VI6XUEU5STYCN4: the side is worked out anew on every tick and kept nowhere. Only a few charges in a hundred of a big battle ride straight at a man, so a whole battle says little about the rule and staged charges in a crowd say more.
- agent2's held branch `men-turn-when-sent-away` changes `core/battle/sim.pmr` too: keep the change small.

### Origin
Promoted from backlog: B-2HDE2SXTGUSF6NKA Ask for room beside a foe at the time the rider gets there, and say how often he takes the sword's side

### Why
`has_room` in `core/battle/sim.pmr` asks where comrades stand now about a place the rider comes to about a second later. If they keep their course, 25 to 29 % of the places it calls taken are free by then and 33 to 43 % of those it calls free are taken (the review of U-44E6I6ZN3MVDYKWH). The cost is a wrong side now and then.

### Done-when
- The room is asked for the time he gets there, or not asked, whichever is simpler and does no worse in battles

### Notes
Carry the comrades on by the same time, or drop the rule and see whether anybody misses it.

A rider could also take the sword's side whenever he sets out and not only where he rides straight at a man: 61 to 63 % of the passes in battles are on that side then, 52 % now, with about as many blows home. The owner has said that a man already to one side stays there (2026-12-30), so that part is the owner's.


## Next
A coder measures three ways beside each other, as now, without the rule, and with the comrades carried on to the time he gets there, and builds the one the criteria name.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
