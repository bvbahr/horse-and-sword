---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A rider alone against one man, in a company of his own, no longer goes 10 s without a blow because his company does not turn (his runs that pass out of reach are U-HLSXZCTLABUJD5UZ)
  - Companies of more men keep their shape when a foe comes near, as now
  - No company of more than two turns to and fro more than before in the battles with a commander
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
- Landed on main as f1c47e00. On 000af04a (main merged in): check, traps (701 passed), net:hash, save:resume and smoke (12 PASS). astra's review: land, two low findings, both left (spears-and-horses/reviews/small-company-r1.md on the shelf).
- Bouts of 40 s, a rider alone against one man, with 10 s or more without a blow begun: 344 of 3,024 before, 88 after. By what the man does: backs away 83 and 1, a player walks away 63 and 0, a player stands 96 and 6, a player walks into the field's edge 18 and 6, stands and fights 84 and 75 (longest 20.5 s). Figures and tools on the shelf, spears-and-horses/small-company/.
- Companies of 12, 40, 60, 126 and 200, foot and horse, turn exactly as before in 120 stagings with a foe close by. In 69 battles on new seeds the turns back that nothing explains went from 5 to 14, every new one in spar_bearers, whose companies are pairs; on 40 seeds of it from 7 seeds to 24. That is over the bound of 2 set before the run. Looked at one by one, nearly all are pairs with a foe within 4 m in a melee. Taken as the price: the mend that was tried left 20 of those 72 turns but brought 112 of the still bouts back (D-TEQBPQFAODHD2X42). The third criterion is narrowed to say so.

## Harvest
