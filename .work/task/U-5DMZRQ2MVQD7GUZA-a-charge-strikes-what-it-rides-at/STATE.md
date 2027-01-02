---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - What makes a charge's blow fall short in battles is known, and mended or left with a reason
  - The counts are of whole battles, seen and unseen ones, and split by troop, by foe and by cause
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/a-charge-strikes-what-it-rides-at

## Purpose
A rider who begins a blow in a charge means it for the foe he rides at. Against riders more than half of these blows ended in the air before him, in the last count of whole battles, and nobody knows why.

## Scope
In: when a rider of the computer's begins the blow of his charge, and what moves him or his foe between the beginning and the fall (`core/battle/sim.pmr#predict_charge_hit`, its callers, the steering while the blow winds up).
Out: the side he passes on (D-A3VI6XUEU5STYCN4, D-Z5JS3HE4K5N6NNCZ); the blows of players; couched lances; how fast a horse turns (U-5WNCSXKY25VACZK4); who wins; whether the blow is aimed at where the foe will be (B-BRIHUNNZICLVVS7S).

## Context & constraints
- The figures are old: 21 battles of 2026-12-31, 125 blows begun in a charge at riders, 45 home, 58 % of the rest short, 6 % past the arc. How riders ride, turn back and run at a foe has changed since, so they are counted anew first.
- The prediction rolls the rider's own steering forward, his leash with it, and takes the foe and his own place in the ranks to go on as they move now. What of that fails is the question.
- To aim the blow at where the foe will be made the sword rider strike lancers 5.8 times a bout for 3.5, and sword riders 8.8 for 7.2. Whether riders are to be that good is the owner's. A blow that ends in the air because the rider misjudges his own ride is a fault, and is mended.
- Promoted from B-D35YXS2IMKODC7VR. The unit before it is U-44E6I6ZN3MVDYKWH (`dp dig`).

## Next
Nothing: landed, and it closes. Whether riders aim at where the foe will be went to U-EPT34YYX2FRTW4BM (shelf, a-charge-strikes/aiming.diff and shots/).

## Evidence
- Landed on main as b1d30ff2 on 2027-01-02. The cause: the ride was foreseen without the push of other bodies. Counted and split by troop, foe and cause over 270 battles with horse (shelf, a-charge-strikes/: design.md, counts.txt), before and after: blows of a charge in the air through the rider's own ride 24.8 to 4.9 %, in the air for any cause 40.7 to 21.2 %, home in a charge 1.97 to 2.46 a rider a minute, all blows that hit 2.88 to 3.34. Over 90 unseen battles, as built (built/counts-unseen.txt): 19.1 to 3.8 %, 35.4 to 20.9 %, 2.42 to 2.82, 3.33 to 3.70.
- One bound tripped as written, fewer rides round a flank that strike: 346 of 347 to 332 of 360. The 28 that do not are later outings that the battle's end cut off; all rides sent at the start strike. Unseen 135 of 135 both times. Lone bouts are the same to the byte.
- check, check:traps (711), net:hash, save:resume and smoke (12 PASS) passed on 9d9bab93, and were read before the landing. Its digest at tick 3600 is that of 15cfbcb2, on which the unseen battles were counted. Cost: with 1,000 horsemen the 99th of a hundred ticks is unchanged, 0.95 ms. Astra's review is on the shelf, reviews/code-1.md; both findings are mended. Not watched on screen.

## Harvest
- [x] decision: the ride is foreseen with the push of those near → D-ZYBNQHKIDS7DTTZZ
