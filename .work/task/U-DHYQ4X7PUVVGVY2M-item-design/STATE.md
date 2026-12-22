---
phase: finalize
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
Belongs with it: B-LAUSP74POXC4JWN3 (attributes and skills for every actor), the owner's word that an avatar looks like the gear it wears and only the floating mark tells players apart (D-POAL7IKML5WCRJDP, on main; 2026-12-22), that riders are looked at again with "real troop trees and actual equipment lists", and that shields may later carry a player's or a faction's mark (B-NUBMPFSQ6WYGNGH4), B-Y5GV7JXAMGNA3L54 (tier ladder and item models), B-OWVAOEYG3K3XGGDS (blows that hurt only what they touch, where shield sizes and armour on a body part come from), and the lasting soldier of U-B4RIGQINFMGKONCQ, who would own the gear. Our own names and items, never copied from another game.


## Next
Have the reworked DESIGN.md reviewed, merge it to main, then make s-gear-counts and s-four-tiers under the milestone, before s-m2-gates and s-playtest-2, and record the later slices in the backlog. When the unit closes, remove gpc21:/scratch/agent2/horse-and-sword/U-DHYQ4X7PUVVGVY2M (trial2/ reruns the numbers) unless s-gear-counts needs it.

## Evidence
- DESIGN.md settles item, quality, sets, tiers, the blow, the look, the bytes at 5,040 soldiers, content and the order of building. An independent review found eight faults (the review beside the published sheet); all are worked in. 
- Trial (gpc21, scratch copy of 8df62bd with armour, drawn sets and a stop at `core/battle/outcome.pmr#judge`; trial2/ in the scratch folder, main.py, whole.py and read.py rerun it). With no armour it ends on the unpatched bench's digest, 0x37db07425905db24 at tick 3,446 of the co-op battle.
- Swordsmen in mail against 2,320 spearmen in the three levy sets, seeds 20261220, 7, 11 and 23, sides swapped, so 8 runs a strength. 100 swordsmen equal this many levies, between strengths that win and lose: no armour 94 (93 to 98), mail 1.5 122 (117 to 128), 2 150 (144 to 156), 2.5 178 (172 to 184), 3 212 (208 to 217), 4 282 (269 to 288), 5 376 (355 to 393). From 2.5: prized mail 196, prized swords 205, all spears prized 143, all spears sound 176.
- The whole co-op battle, both sides alike, those seeds with 31 and 43, from the first fallen to the end: 56 s today, 57 s with mail 1.5, 59 s with 2.5, 60 s with 3 and with 4.
- Tick, crush, 600 ticks, 1 thread, 12 runs each, taken in turn, same digest: p50 3.22 ms before, 3.29 ms with the armour rule and 12 entries. The host was busy (load about 60), so p99 (7.7 and 8.2 ms) says little.
- Not run: players in the seats, four ways to strike, any frame. The design marks its frame and force-bar figures as an estimate or arithmetic.
- The reviewer checked the fixes and agrees with the first option of all six questions; the five small points it still named are worked into DESIGN.md and the sheet. The published sheet is drive-calls/2026-12-22g-items/ on the shelf, with the review beside it.
- The owner on drive-calls/2026-12-22g-items (2026-12-22): anything may differ in a troop, though mostly it is alike; mail takes 2.5 off a blow; three small grades to start; four tiers, rabble below the levy; rising takes both experience and gear, by a mechanism that spares the player picking each upgrade; gear that counts and the tiers come before the next playtest. DESIGN.md follows it.
- Reviewed twice after the owner's answers, all findings worked in. Split into s-gear-counts, which holds the design, s-four-tiers in the milestone's plan, and B-SEXVNBOZKB3L3MEG.

## Harvest
- [x] decision: a troop names up to four sets of items, and each troop-and-set pair is one entry of the table the sim reads; a fight never looks at items
- [x] decision: armour takes a fixed amount off a blow, with a floor, since a percentage is the same as more health
- [x] decision: a tier is a troop's step and says what a soldier is given; experience and skill belong to the person
- [x] learning: judge a trial battle by the game's own end rule, with sides swapped and several seeds; a hand-made rule (40 % of the smaller side) had named the wrong winner
- [x] learning: splitting a unit into equal entries of the unit table keeps the digest, so sets can come before any value changes
- [x] backlog: build the slices of DESIGN.md section 8 that the owner chooses
- [x] (in s-gear-counts) backlog: the force bar (client/served.pmr#forces) rates 100 swordsmen as 141 spearmen, while trials say about 94; it leaves out reach
- [x] (dropped: main is at 12 now, and the design says who takes the next) backlog: soldier-record and main both call their save version 11, with different layouts; whichever merges second takes the next number
