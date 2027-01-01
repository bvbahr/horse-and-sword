---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - Two riders staged 1.403 m apart both land blows, never three cooldowns without one
  - 'Two who stand and fight come to rest: each moves 0.05 m and turns 10 degrees at most in 20 s'
  - In 24 battles of spar_bearers no rider with a sword goes 5 s without a blow mostly within 2 cm out of reach of another
  - Lances in duels and the man on foot before a rider come out as on main
---

# task/two-riders-strike

## Purpose
Two riders with swords can stand side by side a few millimetres out of reach and not strike, for as long as nothing pushes them. Two who are the last of a battle could stand so for good, and a player sees two fighters do nothing.

## Scope
In: how a rider who fights beside his horse comes the last few millimetres to his place (`core/battle/sim.pmr#ride_beside`).
Out: where he stands (`standoff_from`), how a horse stops anywhere else, a sword's reach from the saddle, which is content the weapons' slice sets (`U-YSXROH2DZUKYP4PQ`).

## Context & constraints
- Side by side the horses fill the whole reach of a sword, 1.40 m, so his place is where they touch and is the end of his reach. `safe_stop_speed` lets a horse stand once some 5 mm of its way are left.
- A place inside the touch keeps the two from ever coming to rest (L-S6TN63FQKCHAN7T5). At 0.98 of the reach each horse turned 2,254 degrees in 20 s, at 5 mm inside 1,368.
- One bounded try. If it holds neither stall nor shaking off, the finding goes back to the backlog with what was learnt.

### Origin
B-NE7ZDDW25XWDCFPG, from the mounted bearer and the man on foot (`U-DRKFOOCY2GF767QL`, 2027-01-01): in 24 battles of spar_bearers (233 s each) four spells of 5.7 to 9.7 s mostly within 2 cm out of reach; none before that unit landed. Tools and figures on the shelf: spears-and-horses/bearer-stands/built/.

## Next
Close.

## Evidence
- On main as `a3a98e7f` (2027-01-01): `47ba99be` and `6c750bbe`. On the merged code `mise run check`, check:traps (692 of 692), net:hash, save:resume and smoke (12 PASS) passed.
- Staged 0.5, 3 and 5 mm out of reach, 20 s: the longest without a blow is 41 ticks, against 600 of 600 before.
- 48 bouts of two riders: 96 of 96 move 0.000 m and turn 0 degrees in 20 s, and all land blows.
- 24 battles of spar_bearers: no spell over 5 s is mostly within 2 cm out of reach (four before). Five spells of 5.3 to 7.6 s are left, and all are chases of one who rides off (at most 2 ticks within 2 cm), as five of the nine before were.
- Lance duels: all rows the same. A man who stands and fights gives 0.3 m at most; the longest beside one who backs away 4.6 s; both as before. The lone rider lands 650/626/571/645 blows for 657/633/585/629; spells over 10 s 12/13/39/33 for 11/18/44/36.
- Review (GPT 6.3 astra, 2027-01-01): land, with one low, a step so small that rounding loses it, mended in `6c750bbe`. On the shelf, spears-and-horses/reviews/two-riders-strike-r1.md.

## Harvest
- [x] learning: L-S6TN63FQKCHAN7T5 says now what cured it
