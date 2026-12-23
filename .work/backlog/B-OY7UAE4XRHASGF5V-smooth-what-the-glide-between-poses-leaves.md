---
created: 2026-12-23
---

# B-OY7UAE4XRHASGF5V Smooth what the glide between poses leaves

## Why
Left over from s-four-aims' bodies (2026-12-23), all of it seen only on screen and none of it new faults of the fight:
- A blow that is dropped by a standing soldier glides to the bare rest pose, and the idle pose takes over in one frame: a spear or a lance hops 27 cm in the median and 56 cm at worst, over 31 cm in 46 of 300 tries; a sword 26 to 32 cm. The same hop ends a blow that is recovered from.
- A blow let go between two ticks lands up to a tick sooner than its release, and its strike begins that much on: up to 55 cm in one frame, with or without a change of way.
- Beyond 75 m limbs do not glide, so a way that changes there snaps, as does a limb of one who crosses 75 m in mid-glide; one who comes back within 200 ms of a change starts its glide late, with a jump.
- What posing keeps of a soldier is kept by its place in the view, so after a long loss of datagrams those after a missing block may glide from another soldier's pose for 200 ms.

## Done-when
- A dropped spear moves no farther in a frame than its strike does
- The rest is judged in play and mended or dropped

## Notes
- The first needs the idle pose under the glide: idle poses are left out while a soldier fights (client/pose.pmr#pose).
- The measuring scripts were the review's; what they posed is client/pose.pmr#pose, frame by frame at 60 a second.
