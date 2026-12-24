---
created: 2026-12-24
---

# B-EAHT7W5X4WY2YHCM A host's save names the troops of blows in flight by their place in the table

## Why
The save of the host's judge stores the unit entry of each pending blow and strike as a number (core/net/fight.pmr, `pending.entry`, `strike.attacker_entry`, `strike.victim_entry`), checked only against the table's length. A save that is loaded with `Under.EditedContent` after a troop was added judges those blows with another troop's weapon and shield. The rest of the save names troops by id.

## Done-when
- A save with a blow in flight, loaded after a troop was put in before the captains, judges that blow as it would have been

## Notes
- Found in the review of the swordsman without a shield (2026-12-23). It concerns the few blows in the air as the save was made, and only a host that goes on under edited content.
