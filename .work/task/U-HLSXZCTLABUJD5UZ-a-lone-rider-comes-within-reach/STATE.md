---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A rider alone in his company against one man who stands and fights him is never 10 s without beginning a blow, in the duels of every weapon a rider has
  - Against a man who backs away, walks along the field's edge or is a player, he goes no longer without a blow than before
  - Riders in companies who charge and ride through still do, and do not stop among the men they ride at
---

# task/a-lone-rider-comes-within-reach

## Purpose
A rider alone against one man who stands and fights him can go 20 s without a blow. He runs at the man again and again and passes him just out of his own reach. Whoever watches sees an armed rider ride past a man for no reason.

## Scope
In: the line a rider takes when he runs at one man and goes out again, with a weapon he strikes beside his horse and with one he strikes over its nose (`core/battle/sim.pmr`, its values in `content/battle/`), a test.
Out: how a company turns (U-PNGPE2343VH7NILW has done that part), how men on foot meet a horse, balance.

## Context & constraints
- Stands on U-PNGPE2343VH7NILW, which took the lone rider's 10-second bouts from 344 to 88 of 3,024. Of what is left 75 are against a man who stands and fights, in 432 bouts.
- In the longest of them the rider runs at the man 20 to 55 times and comes to 1.5 to 2.3 m of him on average; his sword reaches 1.40 m.
- D-L3VCRDVC4UB37X5O: two who fight want the same distance. D-QSKPGJURG5NUFMGU: a man on foot thrusts at where the horse will be. Neither is to be undone.
- Nobody is owed a balance or an outcome. The choice comes from saved state, is the same on one thread and on four, and allocates nothing in a tick.

## Next
A designer finds why the runs pass out of reach and tries a mend; then a coder builds it.

## Evidence

## Harvest
