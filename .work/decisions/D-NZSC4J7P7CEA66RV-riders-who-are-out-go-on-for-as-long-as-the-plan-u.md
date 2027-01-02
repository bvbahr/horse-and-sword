---
status: accepted
date: 2027-01-02
read_if:
  - you change what ends a ride round a flank or a strike
  - a side takes up another plan while its riders are out
refs:
  - core/battle/ai.pmr#wing_allowed
  - core/battle/ai_plan.pmr#assignment_for
  - core/battle/ai_test.pmr#test_flank_ride_outlasts_a_plan_that_would_not_send_it_yet
---

# D-NZSC4J7P7CEA66RV Riders who are out go on for as long as the plan uses their wing

## Context
A side that holds a flank back sends its horsemen round the other flank, and after half a minute takes up a plan that sends riders out only once its front fights. That condition was also asked of riders who were already out. So they were called back half-way in every one of 45 battles and ridden at the spearmen's front, and none of their rides struck.

## Decision
What a plan waits for is asked when it sends riders, and not again. Riders who are out go on, and are given their strike, for as long as the plan uses their wing at all.

## Why
- How much of a front fights comes and goes with each company that meets a foe, so a mission that hangs on it is ended for reasons that have nothing to do with the riders (D-BAJ73I22QFXZ6AM7).
- Letting every plan send its riders at once would have struck as often, but takes away a wait that the plans are meant to have, and orders rides that then turn on a foe on the way.
- It takes conditions away and adds none, and nothing new is saved.

## Consequences
- Under a plan that waits for its front, riders who are out strike after that plan's own wait, even if the front never fights. They can arrive well before their infantry.
- A strike has no end of its own but the fall of its foe, a wing the plan no longer uses, or a fight on the way. Riders can follow a foe who draws back. That was so before.
- A save that is loaded under changed content keeps a strike which the new content would not have begun, unless the plan no longer uses that wing.
- A strike on a wing the new plan does not use is called back before riders look to their own defence. Left to the check that follows, they would go on at the one they were sent at with a nearer foe at hand.
