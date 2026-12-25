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
awaiting: owner
awaiting_since: 2026-12-24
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
Hold: the owner says on drive-calls/2026-12-24e-dropped-blow whether 0.65 s to come to rest is right and whether 5 % more posing time is taken

The branch dropped-blow is finished at d2f8ca3 and its review is over with nothing above low. What the criteria leave open is on the sheet: 0.65 s to come to rest, a dropped spear that moves faster than it stabs, and the cost. On a yes to both, word the first, second and fourth criterion as the owner took them, merge and close. Another time to rest is rest_ms in content/render/poses.json; more time only where the way is long is not built.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, 37479fb against c729383, render-gate-crush on rob1.lan, two runs each, same frames: posing 8.29 ms against 7.95 at the median, +4.2 %, runs of one build 0.10 ms apart. The 2 % criterion is not met. The frame's processor time is 11.75 ms against 11.53, p99 17.16 against 16.69, within the limits of 16.67 and 33.3.
- 2026-12-24: a dropped blow, a start from idle and a stop move the tip no farther than the strike does, for every weapon standing. A recovery still does (1.0 to 1.63 times), by the content's recover_ms and not by a hop; the first frame of a blow let go does for lance (1.04) and both hands (1.13), which have less time to land in. Landing ticks, net:hash and 42 still pictures are as before.
- 2026-12-24, independent review of 37479fb: the blend is sound, no hop is left in 11 sequences over 60 pairs of kind and blow. To mend: the start of every blow showed 50 to 80 ms later, a blow first seen landed was drawn idling, and the test's bound was too wide. With the true bound a dropped blow of a shielded spear moves faster than its stab (8.8 cm a frame against 5.3), without a jump: criterion 1 is not met for it.
- 2026-12-24, 8d1243a against c729383, render-gate-crush on rob1.lan: posing 8.25 ms against 7.84 at the median, +5 %, runs of one build 0.10 ms apart; the frame's processor time 11.75 ms against 11.40, p99 17.38 against 16.54. The 2 % criterion is still not met.
- 2026-12-24, second look by the reviewer at the fixes only (37479fb to 8d1243a): the mends hold, a blow or guard begun from full idle shows as on c729383 to 0.1 mm over 60 pairs, a landed blow idles by nothing, no hop in 16 sequences; nothing above low is left. mise run check passes on the merge with main. A strike let go between two ticks starts faster than a whole one by as much as it has less time to land in (up to 1.13 times, both hands).
- 2026-12-24, d2f8ca3: a last try at the cost (asking whether the blow moved on before paced) took off 4 % of the extra and was dropped; it stays at +5 %. The test holds a recovery to 1.5 even shares of the way plus the idle's own movement, a dropped blow to a measured 3 (2.5 seen, a jump reads over 30); both fail with the blend off, the let-go bound fails with pacing off. mise run check passes.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a fight and idling are blended by where the blocks are placed, over rest_ms and only near the eye; a fight begun from full idle ends it at once, since its start is read, and one begun on the way to rest goes on from there
- [ ] learning: a blow let go exactly on a frame hides the jump of its first frame, so a probe must let go between frames
- [ ] learning: unpaired wall times on a shared host cannot tell 2 % apart; both builds at once on one core narrow it, a quiet host settles it
- [ ] backlog: the third and fourth points above, which are out of scope here
- [ ] backlog: with them, a landed blow first seen within rest_ms of a dropped one is drawn up to 2.6 m off for 200 ms, since the limbs' glide is not ended by the landing
- [ ] backlog: a weapon recovers from a blow up to 1.63 times as fast as it struck, by the content's recover_ms
- [ ] backlog: the posing cost, if it stays above 2 % and the owner takes it
