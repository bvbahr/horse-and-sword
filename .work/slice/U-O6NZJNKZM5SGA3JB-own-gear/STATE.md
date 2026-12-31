---
phase: initialize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - Between battles a player opens their own character's gear, sees what they wear and what the company holds, and changes any of it
  - In the next battle the character fights with exactly that gear, the same on the host and on every client, and looks like it
  - What a player wears and what the company holds survive a save, a resume and a rejoin
  - An independent Claude review leaves nothing at medium or above, with mise run check passed on the merged code
  - The owner has played it and says whether choosing gear is worth the trouble
awaiting: owner
awaiting_since: 2026-12-31
---

# slice/own-gear

## Purpose
A player chooses what their own character wears and fights with, out of what the company has won or bought, and goes into the
next battle with exactly that. It gives "from rags to riches" something to hold, and lets a player choose which weapon to
practise (the owner, 2026-12-31).

## Scope
In:
- Gear as goods of the campaign that have a price and a weight, are found among the spoils, bought and sold, and kept in the
  company's store.
- What each player's character wears: weapon, shield, head, body, cloak; changed between battles by their own player only.
- The way into the battle: one entry of their own for each such fighter, on the host and on every client.
- A body that shows exactly that gear.
- The Gear page, and what the other seats are told.

Out:
- Gear for soldiers one by one (D-KFSHJL3IKMMU7E5P); better gear as the condition for men to rise.
- More than one weapon at a time, bows and two-handed weapons (B-FHJTPXX24ELDZAWF).
- Weight in battle, repair, smiths and named pieces.
- A horse of one's own, unless the owner's answer to `horse` brings it in.
- Skills and ranks themselves (U-QR225ZH2H6TNE3D3); this slice only settles which weapon is in the hand.

## Context & constraints
- The item design (`git show f8704442:.work/slice/U-MIH6FXRB2M275AK6-s-gear-counts/DESIGN.md`) holds: slots, grades, how armour
  works. Items, grades and sets are built; this is its slice 5, and the foot half of its slice 4 (bodies from items).
- The fight reads one byte per soldier into the table of units (D-O5POPJ36FLPMY5D7) and its contact geometry from the drawn bodies
  (D-ENMXGY6ZVKDLQPSP).
- An avatar shows exactly its gear, and only the mark tells whose it is (D-POAL7IKML5WCRJDP).
- Two lines: what lies in `core/battle`, `core/net`, `core/save`, `core/shapes`, `client` and `content/battle` is built on main
  and comes over by a merge; `campaign-spike` never goes back to main.
- The skills slice (U-QR225ZH2H6TNE3D3) is being built in the same campaign files and goes first.
- At 5,000 people nothing may cost by person each day.
- Content holds values and code holds mechanisms: no item, troop or skill is named in code.
- No saves, wire formats, balance or unchanged outcomes are owed to anybody.


## Next
Hold: The owner holds the drive (2026-12-31: "hold drive after inflight work is done"). Answers on the sheet are written down, but nothing is built until the owner lifts it.

Steps 1 and 2 are on main (18654fdd, task U-G6QVY6OKYXOCKPB6; scenario `own_kit`). Step 0 is still open: the owner's answers, of which `mixes` decides whether step 3 is built. The campaign's steps wait for the skills slice. The sheet is gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-31-own-gear/own-gear.ask.json (`store`, `mixes`, `horse`, `loss`, `source`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Review of design, plan and sheet, 2026-12-31, by an independent Claude: on the sheet two findings at medium, in the plan five (who is given riders, `World.spawn`, a kit nobody checks before the battle, `mixes` before step 5, the pace of learning measured in other clothes), all worked in. Report in reviews/ beside the sheet.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
