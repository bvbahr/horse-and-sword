---
created: 2026-12-31
---

# B-GW67XKQNEDRLBHLR Seat the player of army_center_breakthrough among the men it has, and test every scenario's seat

## Why
`mise run play` of the scenario `army_center_breakthrough` ends with "battle.seat.member must be from 0.0 to 149.0": d341a8ea made its west-echelon 150 men where it was 160, and content/render/scenarios/army_center_breakthrough.json still seats the player as number 159. Of all the scenarios in content it is the only one, and no test starts them.

## Done-when
- The scenario starts, with the player in the west-echelon
- A test reads every file in content/render/scenarios with the battle it names, and fails when a seat is not there

## Notes
TODO
