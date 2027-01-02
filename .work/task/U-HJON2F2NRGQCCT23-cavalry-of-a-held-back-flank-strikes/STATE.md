---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - In most battles of that scenario the horsemen who are sent round a flank strike it, or are not sent
  - Rides in the other scenarios strike as often as before
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/cavalry-of-a-held-back-flank-strikes

## Purpose
Whoever fights a side that holds one flank back meets its horsemen on the other flank, instead of seeing them ride about for the whole battle.

## Scope
In: what ends a ride round a flank when the plan changes, and when such a ride is ordered (`core/battle/ai.pmr`, `core/battle/ai_plan.pmr`).
Out: the way the riders take (U-A2ZA4Q63V2MYT6BS); which plan a side picks; who wins and how long battles last.

## Context & constraints
- "That scenario" is `army_refused_flank`, 45 battles of the list on the shelf.
- It changes the same file as the echelon (U-3GA2RN6YYZXIKPLZ) and the cavalry's ride (U-A2ZA4Q63V2MYT6BS) and lands after both.
- Only what is saved may decide, the same on one thread and on four and after a load.

### Origin
Promoted from backlog: B-KTKGS3CMKXVXKQ6D Cavalry of a side that holds a flank back never strikes

### Why
In the scenario where one side holds a flank back (`army_refused_flank`), its horsemen are sent round the other side's flank twice in a battle and never get there. Counted over 45 battles and 90 rides on main as of `7c6cc9ee` with the echelon's branch merged in: the first ride is ended by the plan's own change after about 30 s in every battle, and the second comes so late that the battle ends first. Whoever plays against that plan sees the horsemen ride about and do nothing.

### Done-when
- In most battles of that scenario the horsemen who are sent round a flank strike it, or are not sent
- Rides in the other scenarios strike as often as before

### Notes
- The counts and the tool are on the shelf: companies-keep-their-foe/cavalry/ (`design.md`, `counts/rides-leaves.txt`, `tool/rides.pmr`).
- It belongs to what the plans do when they change, not to the way the riders take.
- After U-A2ZA4Q63V2MYT6BS has landed: it changes the same file.


## Next
Landed on main as `a452533c`; to be closed.

## Evidence
- Horsemen strike: every ride strikes or is turned on a foe who came in 45 of 45 battles of `army_refused_flank` and in 45 of 45 with unseen seeds, in none of either before (the coder's counts on `3859a721` against `195c9f83`; shelf, companies-keep-their-foe/held-back-flank/built/).
- Other scenarios: `army_asymmetric` 121 of 122, `army_personas` 45, `tactical_flank` 90, unseen 115 of 116, 45 and 90, each the same before and after. Returns for nothing over the 405 battles stay at 0, 5 and 0 (horse, line, reserve). A reserve is back at a foe it left 379 times, 334 before: one more in each `army_refused_flank` battle, which U-4HFSOWCM6C3WQ2VC looks into.
- Checks on `9d3a661e` (main merged in), read before the landing: check, check:traps (708 passed), net:hash, save:resume, smoke (12 PASS).
- astra's review (shelf, companies-keep-their-foe/reviews/held-back-1.md) agrees to the change of the older tests R5.1a, M6, F1 and F2. Its medium, that a strike has no end of its own, was so before and is left. Its point on the new test was mended in `ddabd453`.
- Not watched on a screen.

## Harvest
- [x] decision: riders who are out go on for as long as the plan uses their wing → D-NZSC4J7P7CEA66RV
- [x] backlog: a reserve leaves its foe to help an ally and is back at him for nothing, once more in each of these battles → already U-4HFSOWCM6C3WQ2VC
