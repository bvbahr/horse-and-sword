---
created: 2026-12-26
---

# B-HQWJ7LSHXAKAGCGN Men on foot time a thrust to meet a galloping horse

## Why
A spear stops a horse it hits from the front (U-UW6NPEEBB6R3ZIVY), but men on foot never hit one at a gallop. They begin the thrust once the horse is within reach, and it lands 0.45 s later, when the horse is 3.4 m further on. In army_personas (seed 1, 150 s) lances stopped all 68 riders who went above 6 m/s, men on foot none; the fastest horse a man on foot stopped in any battle went 5.4 m/s. A line of spears is thus no danger to a charge, which is what the owner wanted it to be (drive-calls/2026-12-25j-weapon-lengths). Riders already lead their target.

## Done-when
- A man on foot with a spear or fork who sees a horse come at him begins his thrust so that it lands as the horse comes within reach, whether a soldier or a player rides it
- Staged charges at a full gallop into a line of spears: how many riders are stopped, before and after, is reported
- Battles before and after are reported; nothing is tuned for them

## Notes
- Asked on drive-calls/2026-12-26g-spear-and-blow, question foot-spears.
- Where it is decided: core/battle/sim.pmr, the branch of `seek` that strikes at `dist <= unit.reach`; `predict_charge_hit` does it for riders.
- The figures come from one seed; players at a full gallop against men on foot were not staged (640 rides at 71 to 91 % of full drive stopped none).
- Not a braced pike, which is a pose of its own (B-3G3MYWJ3FFC35SHS).
- held: asked on drive-calls/2026-12-26g-spear-and-blow, question foot-spears
- Owner answered yes (2026-12-27, drive-calls/2026-12-26g-spear-and-blow, foot-spears): spearmen on foot time their thrust to meet a galloping horse. Best built once weapon lengths land.
