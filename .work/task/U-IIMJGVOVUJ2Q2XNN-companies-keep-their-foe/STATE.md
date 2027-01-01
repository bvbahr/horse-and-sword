---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - In the battles with a commander no company that stays where it is turns to one foe and back to the other, or back to a foe it has just left, unless something in the battle changed
  - Tests hold it, for a company that holds and for one in reserve, and fail when the mend is broken on purpose
  - A company still turns to a real threat as soon as it did before
---

# task/companies-keep-their-foe

## Purpose
Whoever watches a battle still sees whole companies swing between two foes on one spot, with nobody fighting. It reads as a fault of the game, and the men walk to go nowhere.

## Scope
In: who decides whom a company faces that holds its place or waits in reserve (`core/battle/ai.pmr`, `ai_assess.pmr`, `ai_plan.pmr`, `drill.pmr`, values in `content/battle/`), a way to measure it again, tests.
Out: how men walk while their company wheels (U-MOWI6OAVKYFXLPUU), new plans and postures, balance, how a player's own orders are carried out.

## Context & constraints
- Nobody is owed a balance or an outcome, and `net:hash` may change.
- The cure is the cause, not a longer wait or a wider margin: D-RBO3HAGVEEIUFIWW (how a foe is chosen may not hang on how the company faces) and D-BAJ73I22QFXZ6AM7 (what ends an order may not be something that obeying it changes).
- A company that a player commands goes by the same drill, so a mend in the drill reaches players' companies too. An order of a player is never turned aside by it.
- Every choice comes from the saved state of the battle, is the same on one thread and on four, and allocates nothing in a tick.

### Origin
From two items of the backlog, B-CHTVRGTUZGA4P4ZE and B-TDMX7YQ63HUDK2NF, both found by U-SY7MA7DRQS3ACERA (`git show 62eaa07d^:.work/task/U-SY7MA7DRQS3ACERA-commander-keeps-his-order/STATE.md`). Of the 14 stretches in which a company still turned to and fro in the 22 battles with a commander (2026-12-31), 7 were holding companies that the drill turned to one foe and the commander to another, each in turn; 4 were companies in reserve that changed their foe every few seconds; 3 followed a real change in the battle.

## Next
A designer finds the cause of each stretch, builds the measure and writes the design; then a review of it, then a coder.

## Evidence

## Harvest
