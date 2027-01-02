---
created: 2027-01-02
---

# B-22X7GJV3J34IQMEZ Cavalry sent round a flank goes to and fro between the foe and the flank

## Why
Cavalry sent round a flank turns back to a foe it has just left, with nothing changed: 11 times in 405 battles on main after U-ETO5IHQAAX74ARWG, 8 before. Most are `west-horse-south` in `army_asymmetric`, which goes to and fro between going at a foe (`EngageSector`) and making ready for the flank (`FlankStage`), seeds 20268225 and 20300225 among them. Whoever watches sees riders wheel about for nobody.

## Done-when
- No cavalry company in those battles goes back to a foe it left within seconds, unless something in the battle changed
- It still strikes the flank as often as now

## Notes
- The tool, the list of battles and the counts are on the shelf: companies-keep-their-foe/missions/ (`tool/`, `counts/landed.txt.xz`).
- From reading only, not measured: the step that sends cavalry to the flank has no exception for a company that already goes at a foe, as the one that sends a company to screen now has (`decide_side` in core/battle/ai.pmr).
- D-JLP7I6PUXVG6TM73 and D-BAJ73I22QFXZ6AM7 say how a foe is taken up and let go, and what may end an order.
