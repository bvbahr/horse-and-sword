---
status: accepted
date: 2027-01-02
read_if:
  - you change when the commander sends a reserve to an ally, keeps it there or takes it back
  - a company is given a mission and loses it again within seconds
refs:
  - core/battle/ai.pmr#reserve_reinforce_retained
  - core/battle/ai.pmr#help_can_move
  - core/battle/ai.pmr#foe_to_keep_or_engage
  - core/battle/ai.pmr#compute_reinforce_order
---

# D-D4FNKLDNFMNMBF6E Help is taken up by how hard an ally is pressed, and let go by whether he still has a fight

## Context
A company in reserve is sent to help an ally who is pressed. It was sent when his distress rose above nought and let go when it was back there. Distress is reckoned from the companies within 50 m, so it jumps with every one that crosses that line, the helper among them: its coming ended the need for it. In 405 battles reserves turned back to a foe they had just left 46 times, 21 of them with nothing changed, and 280 missions of a few seconds ended for nothing.

## Decision
Help is taken up by how hard the ally is pressed and let go by whether he still has a fight. A helper is sent on to another only if its ally would hold without it, so he is judged with the helper left out, and only to one clearly nearer to it than its own. On its way it turns off only for a foe who threatens it or is by its ally. A company that already goes at a foe keeps to him while he is near enough, mission or none, and is not sent to screen a flank from there.

## Why
What ends a mission may not be something that carrying it out changes. Two limits apart on the same number were not enough, since one company that comes or goes moves it past both. How hard two allies are pressed changes from second to second, and a helper sent after that walked to and fro between them while both fell. To keep it with its first ally for good left others without help for half as long again, so it is distance that decides.

## Consequences
Reserves turn back for nothing once in those battles, and short missions that end for nothing are half as many. A reserve can stay with an ally who no longer needs it while another is pressed: of 1,057 companies pressed before and after, 17 got help later or not at all, and 71 sooner. If an ally falls as another foe comes close, his helper turns to that one a second late. An ally in need waits if he is no nearer to the helper than the one who has it: in `army_asymmetric` pressed companies go without help a seventh longer.
