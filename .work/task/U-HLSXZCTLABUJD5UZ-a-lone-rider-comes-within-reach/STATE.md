---
phase: finalize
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
A coder builds and tests the mend that was tried. The new run begins while the horse still gallops across the way to the man, its line stops following him from 2 m on, and it is asked for a full gallop all the while, so it drifts past. Now he makes for the place beside his foe until he is as near to it as he passes them, no faster than lets the horse come round, and a run that is out of time goes back to riding up.

Taken by the lead: in companies, riders stand for 6.85 % of their time near a foe where it was 6.42 %, since more of them reach their man. Stands of 3 s and more are 2 in 24 battles, and were 1.

## Evidence
- Landed 68eec3f5. Against a man who stands and fights: bouts with 10 s without a blow 75 -> 0 of 576, longest 20.5 -> 7.4 s; 2,880 fresh bouts 407 -> 1 (lance, 12.6 s), traced, two cures tried and neither was better, accepted by the lead and the reviewer.
- Against a man who backs away, walks along the edge or is a player: 13 of 2,592 bouts at 10 s, longest 11.7 s -> 0, longest 9.5 s. Two rows of 24 bouts have a longer longest wait (7.5 -> 9.2 s, 6.8 -> 8.6 s).
- Companies, 24 paired battles: runs with a blow 42.4 -> 45.5 %, ridden on within 1.5 s 46.0 -> 43.9 %, standing near a foe 6.42 -> 6.85 % of the time.
- On 44bccbea: check, check:traps (704), net:hash, save:resume, smoke (12 PASS). Design, tools, film and both reviews on the shelf under spears-and-horses/.

## Harvest
