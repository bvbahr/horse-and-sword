---
phase: finalize
parent: U-7JYCORBLMYU3K643
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A leg of flight is tested against a posed fighter's body, horse and shield, at rest or raised, on foot, mounted or pinned, and gives the earliest solid with a tie-break that no scan order changes
  - Every cheaper bound agrees with an uncut brute-force oracle bit for bit, and the hits agree with where melee contact places the same solids in the world
  - mise run check passes
---

# task/missile-contact

## Purpose
Say whether, where in the tick, and on what a missile lands, by the drawn shapes that melee contact uses (`D-RPXTEBYEFLLWUSEA`).

## Scope
In: the test of one leg of flight against one posed fighter, its cheaper bounds, and the brute-force oracle that proves them.
Out: the walk of the grid that finds the fighters near a missile, damage, and anything in the runner, which come with the wiring.

## Context & constraints
- The design turns a target into its frame once. A mounted target now has two frames, the rider's and the horse's, and its pinned arm is solved for each yaw (`D-ENMXGY6ZVKDLQPSP`, `core/battle/contact.pmr#follow`), so the test follows that instead.
- A bound must be proven never to lose a hit, and by an oracle, since a digest cannot show it (`L-SAG26UYNULBIZRSI`).
- Needs the missile kinds of `U-QKDKX5MEW6SBPU4E` for `radius_m` and `shield_stops`.


## Next
Nothing: landed on main as `f959e151`.

## Evidence
- Commits `8f0e2816` and `aa49e388`, on main by the merge `f959e151`.
- `core/battle/missile_contact_test.pmr`: 20,000 random trials of two fighters agree with an uncut scan in reverse order to the bit, half of them just clipping a rim, with more than 200 each of shields, horses, pinned arms, fighters afoot, misses and starts inside. 3,000 trials agree with the solids as melee places them in the world. A shield at rest covers its side, and a table of ties holds their order.
- Sixteen ways of breaking the module each fail that test, six of them bounds made 3 to 5 % too small; a seventeenth, the order of a shield in a tie, failed the table of ties at `8f0e2816`, and that table has not changed since. (The message of `8f0e2816` says twelve ways where eleven had been tried.)
- An independent review searched 600,000 more trials aimed at rims and corners and found no hit lost to a bound.
- No shipped rider has a pinned arm yet, so the test gives one a stand-in. `mounted-bearer-sword` will ship one, which the trials then meet by themselves.
- `mise run check` on `aa49e388` passed.

## Harvest
- [x] learning: trials must clip the rim that a bound guards: recorded
- [x] backlog: the walk of the grid needs the height of the tallest shape: kept in the slice's context
