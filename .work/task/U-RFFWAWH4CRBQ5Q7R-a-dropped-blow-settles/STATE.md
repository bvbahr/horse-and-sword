---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - The tip of the weapon of a standing soldier whose blow is dropped, or who recovers from one, moves no farther in a frame than it does in that blow's strike, for every weapon and way
  - The first frame of a blow let go between two ticks moves the tip no farther than the strike's fastest frame does
  - A blow lands on screen on the tick the host rules it, as before
  - Posing 5,000 soldiers costs no more than 2 % more than before in the crush, interleaved runs
---

# task/a-dropped-blow-settles

## Purpose
Blows are read by how weapons move, so a weapon that jumps without a blow behind it misleads the player who watches it. A dropped blow should come to rest as an arm does. Wanted before the owner's playtest, which judges reading and stopping blows (step 7 of the milestone).

## Scope
In:
- the way from a dropped or recovered blow, or a guard let down, to how a standing soldier idles;
- the first frame of a strike let go between two ticks;
- riders and their lances as well as foot.

Out:
- soldiers beyond 75 m, and a soldier who takes another's place in the view after a long loss of datagrams;
- how poses, idling or the times of a blow look otherwise.

## Context & constraints
- Idle poses are left out while a soldier fights, and come back in one frame when the fight's pose is over (client/pose.pmr#pose).
- Whatever fades must be gone when the blow lands (L-CNGSU6V2JNFSMX5Q).
- It only shows: the rules, the host and the client's own fighter are not touched.
- Posing thousands is the largest part of a frame's work on the processor (D-BL4EQ7G7ZG3F3M3I), so what is added is paid only by those who come to rest.

### Origin
Promoted from backlog: B-OY7UAE4XRHASGF5V Smooth what the glide between poses leaves

### Why
Left over from s-four-aims' bodies (2026-12-23), all of it seen only on screen and none of it new faults of the fight:
- A blow that is dropped by a standing soldier glides to the bare rest pose, and the idle pose takes over in one frame: a spear or a lance hops 27 cm in the median and 56 cm at worst, over 31 cm in 46 of 300 tries; a sword 26 to 32 cm. The same hop ends a blow that is recovered from.
- A blow let go between two ticks lands up to a tick sooner than its release, and its strike begins that much on: up to 55 cm in one frame, with or without a change of way.
- Beyond 75 m limbs do not glide, so a way that changes there snaps, as does a limb of one who crosses 75 m in mid-glide; one who comes back within 200 ms of a change starts its glide late, with a jump.
- What posing keeps of a soldier is kept by its place in the view, so after a long loss of datagrams those after a missing block may glide from another soldier's pose for 200 ms.

### Notes
- The first needs the idle pose under the glide: idle poses are left out while a soldier fights (client/pose.pmr#pose).
- The measuring scripts were the review's; what they posed is client/pose.pmr#pose, frame by frame at 60 a second.

## Next
A coder works on the branch dropped-blow; the lead looks at the clips, and an independent review follows.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: the third and fourth points above, which are out of scope here
