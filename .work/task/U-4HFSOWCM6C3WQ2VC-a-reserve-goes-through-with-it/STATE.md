---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - A reserve that is sent off goes on until what it was sent for is done or the battle has changed.
  - Over the 405 battles the companies of a reserve that are really turned back for nothing, to a foe they left or to an ally they left, fall from 79 to a third of that or less, and short missions of reserves ended for nothing do not grow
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
Landed; what is left is to close.

## Evidence
On main as `7403af0d`. Counted on `e800cf7e`, from which the landed code differs by a comment and a test:
- Reserves really turned back for nothing: 79 before, 6 now over the 405 battles, 78 and 6 over 225 unseen ones (a third would be 26).
- Short missions of reserves ended for nothing: 107 and 35, unseen 116 and 42. Returns for nothing of line, cavalry and reserve in sum: 5 and 4, unseen 1 and 1.
- Seconds in which a pressed company had no help though a reserve was free, and those in which the free one was screening a flank: 4,761 and 327 before, 4,639 and 334 now; unseen 1,776 and 323, now 1,782 and 339.
- Rides round a flank that strike: 686 of 688 before, 671 of 672 now. The one that does not is dropped because the riders' ranks overlap an ally who walks beside them; it is sent again 5 s later and strikes. Once in 672, so it is not followed up.
- `checks.sh` on `d24d50f4`, read before the landing: check, check:traps (709 passed), net:hash, save:resume and smoke (12 PASS) passed. The new test and the one of how long help lasts fail without the rule, and the latter without the margin between two allies.
- astra's review found nothing that blocks it: the shelf's companies-keep-their-foe/reviews/reserve-goes-through-1.md. Its medium, that an ally in need waits if he is no nearer than the one who has the helper, is the rule's price and is counted above.
- Not looked at on screen.

## Harvest
- [x] decision: on its way a helper turns off only for a foe of its own or of its ally's, and is sent on only to an ally clearly nearer: added to D-D4FNKLDNFMNMBF6E
