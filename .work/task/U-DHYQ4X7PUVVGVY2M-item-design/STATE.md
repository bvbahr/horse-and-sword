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
Have DESIGN.md and the draft sheet (gpc21:/scratch/agent2/horse-and-sword/U-DHYQ4X7PUVVGVY2M/sheet/items.ask.json) reviewed, publish the sheet for the owner, then split what they choose into slices. Compare section 8's seam with s-four-aims' design once that is written.

## Evidence
- DESIGN.md settles item, quality, sets, tiers, the blow, the look, the bytes at 5,040 soldiers, content and the order of building. The owner has not answered yet.
- Trial with content-only copies (gpc21, today's rules at 8df62bd, one seed, 1 thread, AI on both sides): 35 runs of the crush and the co-op battle, each side wearing one armour value, given as damage less armour with a floor of a third. Co-op, from the first fallen until a side has lost 60 %: 50 s at armour 0, 55 at 1, 60 at 2, 65 at 3, 70 at 4, 80 at 5, sampled every 5 s. A side in armour 3 against 1 keeps 1,566 of 2,520 when the other breaks; with 80 % of the numbers it wins, with 70 % it loses.
- Six units with the values of today's three, one set per side, end on the same digest as the three: crush 0xe02d6bc467b5955d after 1,500 ticks, co-op 0x3cfbed452b54d7c6 after 3,600. So more entries in the unit table change no battle.
- Not run: mixed sets in one troop, players in the seats, the tick's cost with armour, any frame. The design marks those as estimates.
- `dert check` calls the draft sheet sound, with a warning that no review is recorded.

## Harvest
- [ ] decision: a troop names up to four sets of items, and each troop-and-set pair is one entry of the table the sim reads; a fight never looks at items (once the owner has answered)
- [ ] decision: armour takes a fixed amount off a blow, with a floor, since a percentage is the same as more health (once the owner has answered)
- [ ] decision: a tier is a troop's step and says what a soldier is given; experience and skill belong to the person (once the owner has answered)
- [ ] learning: a side's armour can be tried without code, as less damage on the other side's units; splitting units into equal ones keeps the digest
- [ ] backlog: build the slices of DESIGN.md section 8 that the owner chooses
- [ ] backlog: soldier-record and main both call their save version 11, with different layouts; whichever merges second takes the next number
