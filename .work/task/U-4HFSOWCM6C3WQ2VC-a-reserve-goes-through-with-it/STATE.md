---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - A reserve that is sent off goes on until what it was sent for is done or the battle has changed.
  - 'Over the 405 battles the companies of a reserve that are really turned back for nothing, to a foe they left or to an ally they left, fall from 79 to a third of that or less, and short missions of reserves ended for nothing do not grow'
  - 'Nobody is sent to and fro in its place: the line''s, the cavalry''s and the reserve''s returns for nothing do not grow in sum, and every rider who is sent round a flank strikes as before'
  - mise run check, check:traps, net:hash, save:resume and smoke pass
---

# task/a-reserve-goes-through-with-it

## Purpose
A reserve company that sets out for a hard-pressed ally arrives there. Today one is stopped half-way by a foe who is busy elsewhere, and another walks to and fro between two allies and reaches neither.

## Scope
In: what turns a reserve from its way while it goes to help an ally (`core/battle/ai.pmr#compute_reinforce_order`, `#help_can_move`).
Out: whom a reserve is sent to, or at, in the first place; screens, which end because the screened foe begins to fight, and that is a change in the battle; the riders' way round a flank and the echelon's way through its gap; balance.

## Context & constraints
- The unit began from 334 times that a reserve was back at a foe it had left. The design found nearly all of them on paper: the helper marches to the same ally, and only the foe that this ally faces changes in its plan. 45 are real, and the count missed 34 helpers sent back to an ally they had left. The second criterion was put on those two kinds.
- D-BAJ73I22QFXZ6AM7: what ends an order may not be something that carrying it out changes. D-D4FNKLDNFMNMBF6E: how help is taken up and let go; it needs an addition when this lands.
- Design, trial, counts and tools are on the shelf, companies-keep-their-foe/reserve-goes-through/. Counts start from `195c9f83` with the held-back flank's rule, which is main's rule since `a452533c`.
- Promoted from B-T6EM6L3UUXBEFNUN.

## Next
A sonnet coder builds the trial on today's main; then astra's review, all checks, and the landing.

## Evidence

## Harvest
