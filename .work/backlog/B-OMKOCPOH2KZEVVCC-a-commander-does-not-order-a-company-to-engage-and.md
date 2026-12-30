---
created: 2026-12-30
---

# B-OMKOCPOH2KZEVVCC A commander does not order a company to engage and to march back in turn

## Why
Whoever watches a battle sees a whole company swing to and fro on one spot. In `army_refused_flank` company 6 stands still from 64 to 94 s and turns at 5 degrees a second, first towards company 4 (free to fight, 64 to 78 s), then back under an order to march (79 to 82 s), and so on twice more. Its men walk many metres to go nowhere, and nobody fights.

## Done-when
- In `army_refused_flank` no company that is out of contact turns one way and back again by more than 10 degrees without having gone anywhere.
- A test holds it, for a commander who may choose between the two orders.

## Notes
- Measured on `7aa1b010` with the watched battle's own seed: `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-lead/posture/order.log` (seconds, company, posture, march mode, ordered, withdrawing, shifting, direction, turn rate, foe, place).
- Not looked into: which plan flips. `core/battle/ai.pmr` gives `Aim.Engage` and `Aim.March` in several places. D-RBO3HAGVEEIUFIWW cured a swing that looked the same, between two foes; here the foe stays the same and the order changes.
- Seen in U-P7FA2GQGFM5AUHLE.
