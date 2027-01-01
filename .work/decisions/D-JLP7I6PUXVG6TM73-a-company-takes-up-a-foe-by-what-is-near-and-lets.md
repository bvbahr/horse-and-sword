---
status: accepted
date: 2027-01-01
read_if:
  - you change whom a company faces, goes at or lets go of, in the drill or in the commander
  - companies turn to and fro between foes
refs:
  - core/battle/ai.pmr#within_release
  - core/battle/ai.pmr#calls_back
  - core/battle/ai.pmr#foe_to_engage
  - core/battle/ai.pmr#compute_reinforce_order
  - core/battle/drill.pmr#turns_to
  - core/battle/geometry.pmr#turning_clearance
---

# D-JLP7I6PUXVG6TM73 A company takes up a foe by what is near, and lets him go only by what its own turning cannot change

## Context
Companies that stood still swung between two foes with nobody fighting: 285 times in 690 battles. Two rules already forbade the cause, one for how a foe is chosen (D-RBO3HAGVEEIUFIWW) and one for what ends an order (D-BAJ73I22QFXZ6AM7). But a foe was still taken up and let go by the clearance between the two bodies, which grows by metres as a wide company turns away, and the drill and the commander each chose a foe of their own.

## Decision
A foe is taken up by what is near now, and let go only by what the company's own turning leaves as it is. Before blades meet, a company changes only to a foe nearer to its own place. The drill decides whom a standing company faces; the commander decides whether it goes at him, and waits for him only if he is about to arrive.

## Why
Taking up by what is near keeps the turn to a threat as prompt as it was. If letting go went by the same measure, the turn itself would undo the choice. A longer wait or a wider margin only slows the swing. Waiting for the faced foe by his posture was tried, and left companies idle for 45 s while he fought somebody else.

## Consequences
- A foe who leaves is followed for longer than before, by up to the way from the company's place to its farthest corner. `hold_release_m` and `wheel_threat_exit_m` may be lowered if that looks wrong.
- It holds as far as a company's place is steady. One that has lost a wing is measured from where its men are, and may still change back.
- A brawl keeps no count of contact, so there a foe at arm's length counts as met. Two such foes may still be taken by turns by a brawling company in reserve; no shipped battle with a commander has one.
- What a mission's assignment changes is outside this rule: a reserve given another mission takes another foe.
