---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A rider alone against one man, in a company of his own, is never 10 s without a blow while the man stands or backs away, nor at the field's edge
  - Companies of more men keep their shape when a foe comes near, as now
  - No company turns to and fro more than before in the battles with a commander
---

# task/a-small-company-turns-close-by

## Purpose
A rider alone in his company goes up to half a minute round a man without striking at him. A player who meets one sees an armed rider circle and do nothing.

## Scope
In: when a company stops turning to a foe who is near (`turn_min_dist_m` in `core/battle/drill.pmr`, its four readers and its values in `content/battle/drills.json`), a test.
Out: how a horse runs at a man and strikes (`core/battle/sim.pmr`), whom a company faces (U-IIMJGVOVUJ2Q2XNN), balance.

## Context & constraints
- Stands on `companies-keep-their-foe`, which changes whom a company faces in the same file.
- The distance is there because a wide company whose foe's middle is near its own would spin on the spot. That is a matter of how wide the company is, and the value is one for all sizes.
- Nobody is owed a balance or an outcome, and `net:hash` may change. The choice comes from saved state, is the same on one thread and on four, and allocates nothing in a tick.

### Origin
B-YN7DV2YOH3KOKNW2, from `U-DRKFOOCY2GF767QL`. Up to 33.8 s without a blow in the duels, and 16.5 s in one bout of 48 at the field's edge; figures on the shelf, spears-and-horses/bearer-stands/.

## Next
A coder measures it again on the new base, mends it and tests it.

## Evidence

## Harvest
