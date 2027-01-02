---
created: 2027-01-02
---

# B-T6EM6L3UUXBEFNUN A reserve that is sent off is taken back within seconds, or goes back to the foe it left

## Why
A reserve company that is sent off is taken back within seconds, or leaves a foe and is at him again a quarter of a minute later. Whoever watches sees a company set out, turn and stand, and the help or the screen it was sent for does not come. Two cases are known, both where a side holds a flank back (`army_refused_flank`) and the first also in `army_personas`:

- A screen (`ScreenFlank`) is let go within seconds once the foe it screens is in a fight far off; a reserve is taken off `EngageSector` after 4 to 8 s.
- A reserve at a foe leaves him to help an ally and is back at him 14 or 15 s later, when he is 34 m off: 334 times over 405 battles, and once more in each battle of `army_refused_flank` when the riders there finish their ride.

## Done-when
- A reserve that is sent off goes on until what it was sent for is done or the battle has changed.
- Over the 405 battles it is back at a foe it was taken from, with nothing changed, far less often than 334 times, and short missions of reserves ended for nothing do not grow.

## Notes
Found by the designs of U-3GA2RN6YYZXIKPLZ and U-HJON2F2NRGQCCT23. Start at `evaluate_screen_retention` in `core/battle/ai.pmr`. D-BAJ73I22QFXZ6AM7 names the kind of fault: what ends an order may not be something that carrying it out changes. The tool that counts missions and its lists of battles are on the shelf, companies-keep-their-foe/missions/; counts with the riders' rule in companies-keep-their-foe/held-back-flank/counts/. No balance is owed.
