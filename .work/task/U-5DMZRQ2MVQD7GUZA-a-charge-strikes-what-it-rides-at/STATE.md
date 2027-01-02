---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - What makes a charge's blow fall short in battles is known, and mended or left with a reason
  - The owner has chosen, with figures and a clip, whether the blow is aimed
  - The counts are of whole battles, seen and unseen ones, and split by troop, by foe and by cause
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/a-charge-strikes-what-it-rides-at

## Purpose
A rider who begins a blow in a charge means it for the foe he rides at. Against riders more than half of these blows ended in the air before him, in the last count of whole battles, and nobody knows why.

## Scope
In: when a rider of the computer's begins the blow of his charge, and what moves him or his foe between the beginning and the fall (`core/battle/sim.pmr#predict_charge_hit`, its callers, the steering while the blow winds up).
Out: the side he passes on (D-A3VI6XUEU5STYCN4, D-Z5JS3HE4K5N6NNCZ); the blows of players; couched lances; how fast a horse turns (U-5WNCSXKY25VACZK4); who wins.

## Context & constraints
- The figures are old: 21 battles of 2026-12-31, 125 blows begun in a charge at riders, 45 home, 58 % of the rest short, 6 % past the arc. How riders ride, turn back and run at a foe has changed since, so they are counted anew first.
- The prediction rolls the rider's own steering forward, his leash with it, and takes the foe and his own place in the ranks to go on as they move now. What of that fails is the question.
- To aim the blow at where the foe will be made the sword rider strike lancers 5.8 times a bout for 3.5, and sword riders 8.8 for 7.2. Whether riders are to be that good is the owner's. A blow that ends in the air because the rider misjudges his own ride is a fault, and is mended.
- Promoted from B-D35YXS2IMKODC7VR. The unit before it is U-44E6I6ZN3MVDYKWH (`dp dig`).

## Next
An opus designer counts where the blows of charges end and why, and tries a mend; a sonnet coder builds it.

## Evidence

## Harvest
