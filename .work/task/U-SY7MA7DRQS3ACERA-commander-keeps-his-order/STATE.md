---
phase: execute
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - In `army_refused_flank` no company that is out of contact turns one way and back again by more than 10 degrees without having gone anywhere.
  - A test holds it, for a commander who may choose between the two orders.
---

# task/commander-keeps-his-order

## Purpose
A company that has nobody to fight keeps still or goes somewhere; it does not swing to and fro on one spot because its commander orders it to engage and to march back in turn.

## Scope
In: the choice between the two orders in the commander (`core/battle/ai.pmr`, `ai_plan.pmr`, `ai_assess.pmr`, values in `content/battle/ai.json`), and the same fault wherever else the shipped battles show it.
Out: how the men face while their company wheels (U-P7FA2GQGFM5AUHLE, the owner's answer), new plans, balance.

## Context & constraints
No balance or outcome is owed to anybody, and `net:hash` may change. A commander must still answer a real threat to his flank at once: the cure is the cause, not a long wait (D-RBO3HAGVEEIUFIWW).

### Origin
Promoted from backlog: B-OMKOCPOH2KZEVVCC A commander does not order a company to engage and to march back in turn

### Why
Whoever watches a battle sees a whole company swing to and fro on one spot. In `army_refused_flank` company 6 stands still from 64 to 94 s and turns at 5 degrees a second, first towards company 4 (free to fight, 64 to 78 s), then back under an order to march (79 to 82 s), and so on twice more. Its men walk many metres to go nowhere, and nobody fights.

### Done-when
- In `army_refused_flank` no company that is out of contact turns one way and back again by more than 10 degrees without having gone anywhere.
- A test holds it, for a commander who may choose between the two orders.

### Notes
- Measured on `7aa1b010` with the watched battle's own seed: `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-lead/posture/order.log` (seconds, company, posture, march mode, ordered, withdrawing, shifting, direction, turn rate, foe, place).
- Not looked into: which plan flips. `core/battle/ai.pmr` gives `Aim.Engage` and `Aim.March` in several places. D-RBO3HAGVEEIUFIWW cured a swing that looked the same, between two foes; here the foe stays the same and the order changes.
- Seen in U-P7FA2GQGFM5AUHLE.


## Next
A coder finds which plan flips and cures it on the branch `commander-keeps-his-order`; then a review, the gates and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
