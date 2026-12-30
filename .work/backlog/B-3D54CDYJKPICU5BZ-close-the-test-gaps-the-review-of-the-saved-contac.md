---
created: 2026-12-30
---

# B-3D54CDYJKPICU5BZ Close the test gaps the review of the saved contacts found

## Why
The review of the saved contacts (U-LNAQXX26NWDSTRH3) broke the code in ways no test noticed. The code is right today; a later slip would give a soldier another's `spent`, or make a player's save refuse to load.

## Done-when
- a round trip of more than 1024 mixed bools covers the second chunk of `put_bools` (`core/bytes.pmr`)
- a test fails when a called-off blow keeps its `stopped` or `victim` (`core/save/battle.pmr`, `refit_spent_blow`)
- the comment in `core/save/battle_test.pmr` that no battle writes the recovery of an avatar is mended, and a save with `landed` on an avatar is shown to load
- a blow dropped because its slot vanished or changed its role releases the soldier who guards against it at once, not when it would have landed

## Notes
TODO
