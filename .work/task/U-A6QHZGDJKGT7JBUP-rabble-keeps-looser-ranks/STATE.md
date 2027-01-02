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
A designer tries it and films it beside retainers, then the owner judges the look on a sheet. A coder builds it after that.

## Evidence

## Harvest
