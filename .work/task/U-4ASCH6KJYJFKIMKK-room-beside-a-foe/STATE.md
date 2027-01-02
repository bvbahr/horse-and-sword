---
phase: finalize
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
Done: on main as `7c6cc9ee`, without the rule.

## Evidence
Bounds written before the counts, tool and raw runs on the shelf, spears-and-horses/room-beside/. Differences are without the rule less with it, a rider a minute, ± one standard error.
- 512 staged charges: blows home 6.88, −0.020 ± 0.029; falls 0.478, +0.001 ± 0.004; stopped by a comrade 1.35, +0.007 ± 0.017. A tenth fewer blows would have shown: two standard errors are 0.8 %.
- 48 battles with a sword for every horseman: blows home 2.51, +0.031 ± 0.012; falls +0.002 ± 0.003. 48 as the content stands: −0.10 ± 0.12 and −0.02 ± 0.07.
- Against a foe at the field's edge 1.2 % fewer blows home, 2.3 standard errors on fresh seeds and 3.1 with the first ones added; the bound, 3 on the fresh ones, was not crossed. Taken by the lead, since keeping the look at the edge did not cure it.
- Comrades carried on to the time he arrives: no better at blows or falls, fewer stops only where riders met riders, and not in whole battles.
- On `521c79bb`, whose code is main's: check, check:traps (705), net:hash, save:resume pass, smoke 12 PASS.
- astra's review (spears-and-horses/reviews/room-beside-1.md): land it, nothing above low. That a rider may press against a comrade for long was not counted by itself; a rider who does so strikes nobody, and the blows home are as many.

## Harvest
- [x] decision: D-Z5JS3HE4K5N6NNCZ
- [x] backlog: none. The sword's side for a man already to one side is settled by the owner's word of 2026-12-30
