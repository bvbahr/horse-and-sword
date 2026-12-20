---
created: 2026-12-20
---

# B-Z3H55VK3ITTU6OMK Aim feel: the guard follows the pitch while held, no hysteresis at the threshold, third person aims without the zoom's tilt, soldiers' guards never drop

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From t-chop-thrust-rules (U-SMQ7EKOGTAEC3OTN) and its review; all the owner's feel calls, to ask on s-chop-thrust's look sheet or after they play it:
- The guard's aim is sampled every frame while the guard is held, so it can flip between high and low mid-guard; the owner said "the next action", which may mean fixing it at the raise (a content flag would do).
- content/battle/melee.json's aim threshold (6 degrees up) has no hysteresis, so near it the guard flickers, and soldiers who see guards see the flicker.
- client/main.pmr aims by the chase's own pitch, without the third-person zoom's tilt, so third person may want another threshold than first person.
- Soldiers keep a guard once raised after a read, while a player's drops when let go; with see_chance soldiers punish stale guards. Whether soldiers should drop theirs too is a feel call.
- see_chance and read_chance are 0.35 placeholders; the kill pace with the 300 ms wind-up is unmeasured.
