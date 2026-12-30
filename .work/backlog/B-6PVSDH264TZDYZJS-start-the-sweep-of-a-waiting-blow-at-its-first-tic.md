---
created: 2026-12-30
---

# B-6PVSDH264TZDYZJS Start the sweep of a waiting blow at its first tick after a reload changes the strike

## Why
A live reload that changes how long a strike lasts, under a soldier's blow that has not struck yet, can start its sweep some ticks into the strike. A blow that starts inside somebody then counts as a hit, where it should be stopped at its start.

## Done-when
- A test that changes the strike under a waiting blow by a reload sees the blow stopped where it starts inside somebody

## Notes
Only with `contact_hits` on, and only by editing `content/battle/melee.json` while a battle runs. Found by the coder of `U-SMJ4P22EVVZE2PMN`; the reviewer did not reach it. `core/battle/world.pmr`, where a reload refits blows.
