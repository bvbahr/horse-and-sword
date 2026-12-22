---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A design on paper says what an item is, what its quality does, how a troop names up to four sets of gear, how troop tiers use them, and what combat reads from them, and the owner has answered it
  - It says what the host, the wire and the save must know of each soldier at 5,000 soldiers, and what that costs
  - What the owner chooses is split into slices
---

# task/item-design

## Purpose
Decide on paper what items, gear and troop tiers are and what combat reads from them, before any of it is built; the owner said to start it now, beside M2 (in chat, 2026-12-22).

## Scope
In: what an item is and what its quality does; armour, weapons and shields; up to four sets of gear a troop; troop tiers; what combat reads from them; how gear shows on the bodies; what the host, the wire and the save must hold; a split into slices; one sheet for the owner.
Out: any code; names and numbers beyond examples; trade, loot and the campaign's economy, except where they would force another shape of item; how a guard without a shield works, which s-four-aims (U-WHTJLQCFA5OJYVJM, branch elbows-study) designs.

## Context & constraints
- D-6JB2OE7R4UTDWKBB: soldiers of a troop differ by their gear, never by looks alone.
- D-IXVTAKKSGLMVXCRF (cornerstone): code holds mechanisms, content holds values and is moddable, so items are content.
- Today content/battle/units.json fixes a unit's weapon, health, damage, reach and cooldown; the clothes are part of the body that content/render/units.json names; there is no armour and no shield in the rules.
- The host keeps 5,000 soldiers at 20 Hz and sends each player at most about 3 Mbit/s (L-APLPD2C7ZUNUSSLQ).
- The owner's soldier-record branch gives a soldier a lasting identity; read it, never write to it.

### Origin
Promoted from backlog: B-5VK4R2P7MUIQW2X3 Design items: gear with quality, sets of gear for troops and their tiers, and combat that reads them

### Why
Soldiers of a troop can only differ, and armour and weapons can only matter, once the game has items. Today it has none: a troop type fixes the weapon, and the clothes are part of the body it is drawn with. The owner wants items designed first, combat to take gear into account, and troop variety to follow from it.

### Done-when
- A design on paper says what an item is, what its quality does, how a troop names up to four sets of gear, how troop tiers use them, and what combat reads from them, and the owner has answered it
- It says what the host, the wire and the save must know of each soldier at 5,000 soldiers, and what that costs
- What the owner chooses is split into slices

### Notes
The owner on drive-calls/2026-12-22c-soldier-variety (2026-12-22): "we need to design items first (and extend the combat to take gear into account)"; "like in Bannerlord, each troop has up to 4 variations, that are actual gear variations - not just visuals and gear quality will play a role too"; "likely, we need to cover troop tiers too". Chosen for the levies: three sorts (felt cap and short cape, long cloak, hood), standing anywhere by chance.
The paper design for looks alone (the DESIGN.md of U-QV3VLZE767BUNQKJ, dp dig shows it) still holds for this: what a player must read in a fight, side and weapon, never varies in a troop; the draw is apart from the face so that shares can change; a standard-bearer or a taken-over soldier changes body as today.
Belongs with it: B-LAUSP74POXC4JWN3 (attributes and skills for every actor), B-X5O6PS65XOFBZIEX (captains with troop tiers), B-Y5GV7JXAMGNA3L54 (tier ladder and item models), B-OWVAOEYG3K3XGGDS (blows that hurt only what they touch, where shield sizes and armour on a body part come from), and the lasting soldier of U-B4RIGQINFMGKONCQ, who would own the gear. Our own names and items, never copied from another game.


## Next
Write DESIGN.md and a draft sheet, have both reviewed, then ask the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
