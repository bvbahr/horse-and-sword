---
created: 2026-12-20
---

# B-JCYXGGWCA23QXQ27 Rework melee to the owner's feel answers: chop and thrust, aimed by looking up or down

## Why
The owner played the co-op battle and stopped none of the 19 blows aimed at their avatar: four directions read from bars over heads could not be read in time. Their melee feel sheet (drive-calls/2026-12-20-melee-feel on the shelf) answered how melee should work instead.

## Done-when
- A blow is an overhead chop or a forward thrust, and a weapon may offer only some of them (an axe without a spike only chops)
- Looking up a little aims the next strike or guard high (the chop and its guard), looking down a little aims it forward (the thrust and its guard); no direction keys
- A blow winds up 300 ms; a guard drops when its input is let go
- The wind-up, the guard and the blow read from the fighters' bodies (raised blade, levelled point, raised shield), replacing the placeholder bars and plates
- The kill pace is tunable content, with room for equipment and skill (veterancy) to change it later
- The owner has played it and called it acceptable, or said what to change

## Notes
The owner's answers on drive-calls/2026-12-20-melee-feel:
- input-mapping: "mouse-movement determines next action's direction. Look upwards (slightly) and the next either attack or block will go above, and look slightly down and it'll go thrust/ahead"
- guard-stays: drops
- direction-sides: "simplify to only overhead strikes (chops) and thrusts (piercing); some weapons can only chop (e.g axes without a spike)"
- directions-and-wind-up: "2 directions: overhead->down and forward thrust. 300 ms"
- kill-pace: accept for now; "should be tunable, but also equipment should play a part (at some point) and skill (veterancy for example)"
- direction-weights: re-suggest for chop against thrust, and per weapon
- telegraph-enough: not yet; bring in the art-style-sketches branch, have weapons act differently, and draw the swinging, thrusting and raising of shields
- telegraph-fixes: revise fully
Supersedes at its finalize D-3U5QR3BGKJDHHMYP (arrow-key guards) and D-WOWQJTKSWEBSLYAT (sides named from the target), both proposed; and B-FLYSVD3V4VUADDBX's three-key guard fallback goes with the arrow keys.
Depends on the camera's free look (it aims by the view's pitch) and on the art branch for the bodies.
- The owner on drive-calls/2026-12-20h-after-m1 (chop-thrust-weights): soldiers see the guard they face and, by a chance, strike the open side (read-guard); no per-weapon mix. Guard countermeasures are later (B below).
