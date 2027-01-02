---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - A rabble's ranks look looser and less even than a retainer's, standing and marching, by values in content
  - The same men stand in the same places on one thread and on four and after a save is resumed, nothing is allocated in a tick, and a tick of 5,000 costs no more than 1 % more
  - 'Rabble still fight as a company: they close, reach the foe and hold their front as on main, within what the design says'
  - check, check:traps, net:hash, save:resume and smoke pass
  - The owner has seen it beside trained troops and said that it stays
awaiting: owner
awaiting_since: 2027-01-02
---

# task/rabble-keeps-looser-ranks

## Purpose
Whoever looks at a line of rabble sees at once that nobody has drilled them. Today they stand on the same grid as retainers and only their clothes tell.

## Scope
In: where the men of a company stand against the grid of its shape, by values of its drill (`content/battle/drills.json`, `core/battle/content.pmr`, `drill.pmr`, `world.pmr`), for the rabble; how evenly they keep step and halt, if that is cheap.
Out: morale, discipline and skill in the fight; how trained troops stand; horsemen; the look of the bodies.

## Context & constraints
- The rabble have a drill of their own, `rabble_line`, whose values are those of `professional_line` to the last digit. `levy_mob` is a drill of looser leashes that no troop uses.
- A man's place is `SlotCoord.of(shape, columns, slot)`, worked out at the start, when a company reshapes or closes up, and when a save is read. What is worked out from saved state needs no field of its own (D-A3VI6XUEU5STYCN4).
- agent2's held branch `men-turn-when-sent-away` changes `drill.pmr` and `world.pmr`: keep the change small.
- No balance and no outcome is owed. A company that no longer fights as one is a fault all the same.

### Origin
Promoted from backlog: B-BWYM6DQX2K57FOVC The rabble keeps a less even formation than trained troops. The owner on drive-calls/2026-12-23b-gear-and-tiers (question rabble, 2026-12-23): "we will make it so that the rabble's formation is less uniform at some point too".

## Next
Hold: How uneven the ranks are to be is the owner's: sheet drive-calls/2027-01-02-rabble, question `ranks` (looser, more-uneven, today)

With `looser` a coder builds the trial as product code; with `more-uneven` a clip close by and the fights at that strength come first; with `today` the unit is scrapped.

What the coder gets: the design and its `trial.diff`, both on the shelf under `rabble-ranks/`, and these points from the review of the sheet, beside what the design leaves to them:
- A company that reshapes where it stands, or is sent by a tap, may get places beyond the field's edge where the grid had none. The trial minds the edge only at the start and for a dragged order.
- The room between men goes by the body of the troop's first set. A fighter with a set of his own and another body is not reckoned with.
- The cost of a tick was not settled by timing (main against itself varied by 2 %); it is to be counted on a battle that has rabble in it.

## Evidence
- The trial (uncommitted in the worktree, on the shelf as `rabble-ranks/trial.diff`) at 0.6 and 0.05 of the spacing: places never nearer than 0.903 m, march, wheel and reshape at most 5 % longer, closing up 1 to 5 % longer on average and just under 10 % at worst; trained troops have main's digests, one thread and four agree, `save:resume` passes. 706 of 707 core tests pass, the other lacks the new keys in its sample; client and bench tests were not run.
- The look, seen by the lead in the stills and the clip: plain close by, hard to see from the command camera at its normal height.

## Harvest
