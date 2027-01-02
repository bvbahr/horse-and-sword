---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - No reserve is given a mission and has it taken back within seconds, unless something in the battle changed
  - A reserve still comes as soon as now when its ally is pressed
---

# task/a-reserve-keeps-its-mission

## Purpose
A company in reserve is sent to help an ally, then to screen a flank, then at a foe, and back, every few seconds. Whoever watches sees it turn on one spot to another foe with each, with nobody fighting, as if nobody led it.

## Scope
In: how the army commander gives a reserve its mission, keeps it and takes it back (`core/battle/ai.pmr`, `ai_plan.pmr`, `ai_assess.pmr`, values in `content/battle/ai.json`), the second echelon of a breakthrough, a test.
Out: whom a company faces under one mission (U-IIMJGVOVUJ2Q2XNN has done that), new missions, how well the commander plans, balance.

## Context & constraints
- 10 of the last 14 unexplained returns to a foe in 690 battles are this, all in `coop_adaptive`, company east-rear. The echelon of `army_center_breakthrough` is sent at a foe 80 m away and is back to reinforcing a few seconds later.
- D-ERTKHWE7GACYMUZU and D-W7372W4XQZPDEO6G say how reserves and plans are kept; D-BAJ73I22QFXZ6AM7: what ends an order may not be something that carrying it out changes; D-JLP7I6PUXVG6TM73: take up by what is near, let go by what turning cannot change.
- The choice comes from saved state, is the same on one thread and on four, and allocates nothing in a tick. No balance and no outcome is owed.

### Origin
B-7DDI554KGZHXLC3G, found 2027-01-01 by U-IIMJGVOVUJ2Q2XNN. The tool that counts turns and its figures are on the shelf, companies-keep-their-foe/.

## Next
A coder builds and tests the mend that was tried. A reserve was sent when its ally's distress rose above 0 and let go when it was back at 0, on a number that jumps with every company that crosses a 50 m line. Now help ends with the ally's fight, a helper whose ally holds without it can go straight to another, and a company that is already closing on a foe is not sent to screen.

Taken by the lead: of 1,113 companies pressed with and without the mend 119 get help sooner and 20 later, all in `tactical_flank`, at worst 75 s where it was 17 s. Each time the reserve was with another ally, where today's code would have kept it too. The echelon still swings, from a cause of its own, and is a backlog item.

## Evidence

## Harvest
