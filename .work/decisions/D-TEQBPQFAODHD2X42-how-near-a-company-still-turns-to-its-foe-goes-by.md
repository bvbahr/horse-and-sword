---
status: accepted
date: 2027-01-01
read_if:
  - you change when a company turns, or stops turning, to a foe who is near
  - a rider alone circles a man without a blow, or a pair of men turns to and fro
refs:
  - core/battle/drill.pmr#turn_beyond_m
  - core/battle/content.pmr#turn_min_dist_m
  - core/battle/drill_test.pmr#test_a_lone_man_turns_to_a_close_foe_and_a_wide_company_does_not
---

# D-TEQBPQFAODHD2X42 How near a company still turns to its foe goes by its breadth

## Context
A company stopped turning to a foe whose middle was nearer to its own than one distance for all sizes, 3.9 to 9 m by the drill. That keeps a wide company from spinning on the spot. A company of one never got out of it: a rider alone circled a man for up to 25 s without a blow, because the company that holds his leash looked the other way.

## Decision
A company stops turning only within twice its own radius, and never farther off than the drill's distance. The hinge on a foe it already touches keeps the drill's distance at every size.

## Why
- What spins is breadth, so the limit goes by breadth. Companies of 12 and more turn as they did in every staging tried.
- On the hinge a narrow company swung to and fro among the men it fought, which is why it is left out.
- Taking the distance from the company's place, as the bearing is taken, and not from its men takes away most of the swing described below (20 such turns are left of 72), but 200 of 3,024 bouts then go 10 s without a blow instead of 88 (344 before). So it is not done.

## Consequences
Companies of one or two in a melee turn back and forth more: in 40 battles of pairs 72 times with nothing in the battle to explain it, against 8 before, nearly always with a foe within 4 m. No other scenario had more than before. Somebody who finds that unsightly should look at where a pair's places are, not at this distance.
