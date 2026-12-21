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
