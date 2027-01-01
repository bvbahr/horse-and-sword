---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - By reckoning, no rider's cape goes more than 2 cm into his horse at a stand, a walk, a gallop, a halt and a rear, nor while he strikes or guards
  - From behind and from the side a rider's cape looks as it did, but for the part that the horse hid, and does not hover over the rump
  - A rider costs no more blocks than now, or what the extra ones cost a weak card is said
awaiting: owner
awaiting_since: 2027-01-02
---

# task/capes-lie-on-the-rump

## Purpose
The cape of every rider who wears one goes up to 20 cm into his horse's rump, and up to 28 cm when he turns in the saddle to strike. Then one sees it go through the saddlecloth; while he sits straight, the horse hides it.

## Scope
In: the capes of seated riders in `content/render/`, alive and fallen, how they move with the rider and the horse, a check that holds it.
Out: capes of men on foot, their colours and cloth, cloth that is simulated, other parts of a rider that touch his horse.

## Context & constraints
- Riders' blocks are counted closely: D-7UP3DQ3KUV4HGGNC (what the horse gave up for the rider's forearms).
- How a body idles and how a rider is coupled to his saddle: D-ORGCN2ZFPWKCNTHR. How far a body may reach against the culling: D-T35VGH4NM46SFMPL.
- agent2 has open branches on the mounted guards in `content/render/poses.json` (U-3YBTGW5EPMWV2GNU), so that file changes as little as it can.
- No code for one body or one id. A value that a designer may change is content.

### Origin
B-F3QWWTTSOEIA3HKK, found 2026-12-31 by the unit of the mounted sword (`git show 62eaa07d`).

## Next
Hold: The owner says on drive-calls/2027-01-02-capes, question capes, whether riders' capes end where they meet the horse: http://10.11.1.21:8765/_/s/wixil6x23x

- With `leave`: scrap the unit with a decision that says why, and delete the branch `capes-lie-on-the-rump`.
- With `cut`: merge main into the branch, have its code reviewed, then check, check:traps, smoke and a Windows run, and land it.

## Evidence
- Built on capes-lie-on-the-rump at 9393307c (pushed, not on main, its code not reviewed): the cape is cut in every frame where it meets the horse. Deepest 28.0 cm before and 1.8 after; check, smoke and check:traps passed. A cape shortened in content alone had to be 0.51 m and hung 14 cm clear of the rump.
- Seen in pictures: a rider who sits straight looks nearly the same, since the horse hides what is inside it; one turned to strike no longer has his cape through the saddlecloth. Against it, by reckoning: in a guard held 60 degrees to the side at a gallop the cape's length jumps 7 to 9 cm at every bound.

## Harvest
