---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - A reserve that is sent off goes on until what it was sent for is done or the battle has changed.
  - Over the 405 battles it is back at a foe it was taken from, with nothing changed, far less often than 334 times, and short missions of reserves ended for nothing do not grow.
  - 'Nobody is sent to and fro in its place: the line''s, the cavalry''s and the reserve''s returns for nothing do not grow, and riders strike as often as before'
  - mise run check, check:traps, net:hash, save:resume and smoke pass
---

# task/a-reserve-goes-through-with-it

## Purpose
A reserve company that is sent off is taken back within seconds, or leaves a foe and is at him again a quarter of a minute later. Whoever watches sees a company set out, turn and stand, and the help or the screen it was sent for does not come.

## Scope
In: when the army commander lets go of a reserve's screen, of the foe it was sent at, and of the help it was sent to give.
Out: whom a reserve is sent to in the first place, unless that is the cause; the riders' way round a flank and the echelon's way through its gap, which have rules of their own; balance.

## Context & constraints
- Two cases are known. A screen is let go within seconds once the foe it screens is in a fight far off, in `army_refused_flank` and `army_personas`; a reserve is taken off a foe after 4 to 8 s. And a reserve at a foe leaves him to help an ally and is back at him 14 or 15 s later, when he is 34 m off: 334 times over 405 battles, and once more in each battle of `army_refused_flank` when the riders there finish their ride.
- D-BAJ73I22QFXZ6AM7: what ends an order may not be something that carrying it out changes. D-D4FNKLDNFMNMBF6E: how help is taken up and let go.
- It builds on U-A2ZA4Q63V2MYT6BS and U-HJON2F2NRGQCCT23, which are not on main yet, and lands after them.
- The tool that counts missions, and its lists of battles, are on the shelf, companies-keep-their-foe/missions/; counts with the riders' rule in companies-keep-their-foe/held-back-flank/counts/.
- Promoted from B-T6EM6L3UUXBEFNUN.

## Next
An opus designer finds the cause and tries the smallest mend.

## Evidence

## Harvest
