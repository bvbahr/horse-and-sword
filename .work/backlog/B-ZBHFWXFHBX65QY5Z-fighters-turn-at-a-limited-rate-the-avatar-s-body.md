---
created: 2026-12-21
---

# B-ZBHFWXFHBX65QY5Z Fighters turn at a limited rate, the avatar's body following the camera

## Why
TODO: the need or problem, and who has it.

## Done-when
- Soldiers and avatars turn at a content rate; a soldier attacked from behind turns before it can strike
- Kill pace on the co-op battle measured before and after, and retuned if the owner asks

## Notes
The owner, sheet drive-calls/2026-12-21b-strafe-arc (2026-12-21), chose "for everyone": soldiers and the avatar's body turn at a limited rate (content, starting at 180 degrees a second), as its own task after t-strafe-stance (D-2TVDGNTQUKDEOZSP). Today a soldier faces its target at once each tick, so attacking it from the side or back gains nothing against its blow; with a turn rate it must turn first. The avatar's body would follow the camera at the same rate while cocked or guarding. Changes the kill pace (already ~20% faster on the co-op battle after the strafe arcs), so measure and retune with it. A sim change: net:hash and saves move.
- From t-strafe-stance: kill pace rose about 20% on the co-op battle (2441 -> 1925 alive at 3600 ticks; hosted 2348 -> 1796), as a soldier's guard covers only its front and it faces its own target; retune with the turn rate if the owner asks. Reactive dodging is hard while every wind-up is 300 ms; check in play.
- 2027-01-02: the soldiers' half is done since D-PQKRP7TP742ZRI5A: they turn at foot_turn_deg_s of content/battle/brains.json, 360 to 450 degrees a second. What is left is the player's own man on foot, who faces the camera at once while he draws back a blow or holds his guard. It touches the files of U-5WNCSXKY25VACZK4 (core/battle/sim.pmr, core/net/predict.pmr, client/served.pmr), so it follows that one.
