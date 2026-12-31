---
phase: finalize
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
On main as `8c0aef23`.

## Evidence
- Landed as `8c0aef23` (2026-12-31), with the mounted sword. All gates pass on `dd4b0602`, which has main merged in: `mise run check`, pomar for three systems, fmt, line starts, reuse, `dp check`, `net:hash`, `save:resume` and smoke.
- The cause: an advancing company kept its foe only while the nearest foe was within `engage_m` of it as it stood, and turning towards him took it out of that, so carrying out the order ended the order. It now keeps him for as long as he is within `engage_release_m` of it at one of the headings it can turn to, and the clock of a march that gets nowhere runs at the share of its pace that a wheeling company walks at.
- `army_refused_flank`: no company swings to and fro on its own seed or on three others (2 stretches with 5 turns back before). Over the 22 battles with a commander: 22 stretches with 30 turns back before, 14 with 18 after. Of the 14 left, 3 follow a real change in the battle, 4 are reserves that change their mind every few seconds, and 7 are holding companies that the drill turns to one foe and the commander to another. No battle has another winner.
- Tests hold it: 14 of 15 rules broken on purpose were caught.
- The lead's measure of how long companies without orders go on at a foe more than 65 m off, anchor to anchor (22 battles, and seven of them on three other seeds): the longest is as long as before (45 s, in `coop_adaptive`), and the most that any grew by is 4 s (20 to 24 s, in `army_refused_flank`). Holding on to a foe for longer does not make companies run after him.
- The lead put the share of pace into one function that drill and commander both use (`content::DrillProfile.wheeling_pace`); six battles are the same to the byte with it as without.

## Harvest
- [x] D-BAJ73I22QFXZ6AM7, decision: what ends an order may not be something that carrying the order out changes (extends D-RBO3HAGVEEIUFIWW)
- [x] B-TDMX7YQ63HUDK2NF, backlog: a company in reserve changes its foe every few seconds
- [x] B-CHTVRGTUZGA4P4ZE, backlog: drill and commander turn a holding company to different foes
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
