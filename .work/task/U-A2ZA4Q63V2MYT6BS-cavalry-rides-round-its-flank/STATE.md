---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - No cavalry company in those battles goes back to a foe it left within seconds, unless something in the battle changed
  - It still strikes the flank as often as now
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/cavalry-rides-round-its-flank

## Purpose
Whoever watches the horsemen of the other side sees them ride round the flank or go at a foe, not wheel about between the two for nobody.

## Scope
In: what sends a company of horse round a flank, keeps it on that way and takes it back (`core/battle/ai.pmr`).
Out: reserves and echelons, which have units of their own; how horsemen fight when they are there; who wins and how long battles last.

## Context & constraints
- "Those battles" are the 405 of the list on the shelf, seen with the tool beside it.
- The counts in the origin are of main as of `f95b39bb`. An echelon's own mend (U-3GA2RN6YYZXIKPLZ) changes the same file and lands first, so this branch starts from it and counts anew.
- Only what is saved may decide, the same on one thread and on four and after a load.

### Origin
Promoted from backlog: B-22X7GJV3J34IQMEZ Cavalry sent round a flank goes to and fro between the foe and the flank

### Why
Cavalry sent round a flank turns back to a foe it has just left, with nothing changed: 11 times in 405 battles on main after U-ETO5IHQAAX74ARWG, 8 before. Most are `west-horse-south` in `army_asymmetric`, which goes to and fro between going at a foe (`EngageSector`) and making ready for the flank (`FlankStage`), seeds 20268225 and 20300225 among them. Whoever watches sees riders wheel about for nobody.

### Done-when
- No cavalry company in those battles goes back to a foe it left within seconds, unless something in the battle changed
- It still strikes the flank as often as now

### Notes
- The tool, the list of battles and the counts are on the shelf: companies-keep-their-foe/missions/ (`tool/`, `counts/landed.txt.xz`).
- From reading only, not measured: the step that sends cavalry to the flank has no exception for a company that already goes at a foe, as the one that sends a company to screen now has (`decide_side` in core/battle/ai.pmr).
- D-JLP7I6PUXVG6TM73 and D-BAJ73I22QFXZ6AM7 say how a foe is taken up and let go, and what may end an order.


## Next
Landed; close.

## Evidence
Landed on main as 10345e06. Design, tool, counts and reviews are on the shelf, companies-keep-their-foe/cavalry/ and companies-keep-their-foe/reviews/cavalry-1.md, cavalry-2.md.

- Horse goes back for nothing to a foe it left 0 times over the 405 battles, 8 times before.
- It strikes as often: 256 rides struck in the 180 battles with a ride, 254 before; 250 on unseen seeds, 248 before.
- On 897a323a: check, check:traps (707), net:hash, save:resume and smoke (12 PASS).
- The verification's medium, an ally who crosses only the riders' outer files, is dismissed after a trial: asking for their whole breadth leaves them among an ally as long (267 s for 266 over 180 battles) and changes their way 198 times for nothing.
- Not looked at on screen.

## Harvest
- [x] decision: what of an ally beside riders ends their way: D-X3233USY3EP6MM5H
