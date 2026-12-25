---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - In first person the player sees their own arms, weapon and shield, posed by the same blows and guards as everyone sees
  - What the player sees of their body, weapon and shield is where it is, so it tells the truth about reach; only the head is not drawn (the owner, 2026-12-24)
  - The owner has seen every way of drawing back and every guard from inside, those that show little named, for sword and shield, sword alone, both hands on a shaft, and mounted
  - The first-person eye is where the avatar's body has its eyes, on foot and mounted
  - Third person and every soldier look as before, and a frame costs no more than before within what the frame gate can tell
  - 'Look (owner): the owner accepts the first-person view from clips or by playing'
awaiting: owner
awaiting_since: 2026-12-25
---

# slice/s-own-arms

## Purpose
A player who fights in first person sees nothing of their own blow or guard, since the plates that told of them are gone and their body is not drawn. The owner chose to draw their own arms, shield and weapon, posed as for everyone, over a mark at the crosshair (drive-calls/2026-12-21a-chop-thrust, "first-person").

## Scope
In: the avatar's own arms and what they hold in first person, on foot and mounted, and the height of the eye.

Out: new blows, guards or bodies; third person; a field of view the player sets.

## Context & constraints
- "Posed as for everyone": the poses of content/render/poses.json are the only source; no set of poses for first person alone, since every new weapon would then need two.
- From inside the head the shield and weapon are often out of view, and some poses show nothing. The owner was told so and prefers it to arms carried ahead, which made a weapon look nearer the enemy than it is.
- Violence, stains and gear are drawn on the player's own arms as on others.
- The branches spectate-gate-races and fluid-formations, which wait for the owner, change client/main.pmr and client/served.pmr; keep the change small there.

### Origin
Promoted from backlog: B-WCFVO3F2RVRYJ6GW First-person melee needs its telegraph in view, with B-37GUJ4FRR6N7AC5J First person sees from the avatar's body, mounted too

## Next
Hold: The owner looks at the view from the own eyes, sheet drive-calls/2026-12-25d-own-eyes (own-view, weapon-reach, unseen-poses)

The fix round is done on own-arms (7d16ddf, pushed); the reviewer takes one look at the fixes and at the words of the owner's sheet drive-calls/2026-12-25d-own-eyes. Then the sheet goes out, and main after their yes. With guard-elbows (f1883a8) it conflicts at the start of pose in client/pose.pmr: keep both, the tier of the own body 0 and else rig.drawn_tier, and stop_blows without its unseen, since the own body is drawn now; the author merged it so in a scratch copy and all 156 client tests pass. Look then at a new guard going out to meet a blow from inside.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, prototype at 8febef3: with a true eye four poses show nothing; carried 0.5 m ahead every draw-back and guard of all five rigs shows at a level look, the two most alike of a rig differing in 7 to 10 % of the view (0 to 2.3 % with a true eye). 37 third-person pictures of 5 repeatable scenes do not differ in a pixel. mise run check, smoke, net:hash and save:resume pass. The frame's cost is not settled: 8 pairs on a loaded host tell only that no large rise is there.
- 2026-12-24, forearms alone at 0.6 m (6afcbad): no two poses of a rig differ by less than 2.6 % of the view (0 to 2.3 % with a true eye, 7.4 % with whole arms at 0.5 m); the arms cover 16 % of it in the shaft's overarm draw-back against 44 %. The 37 third-person pictures do not differ in a pixel; check, smoke, net:hash and save:resume pass.
- The owner on drive-calls/2026-12-24d-own-arms (2026-12-24), own-arms, neither: 'can't we just position the camera in the head (eyes) and make the head invisible? The illusion right now that the weapon is nearer the enemy than it actually is does _not_ work - it actively misleads the player'. Shaft-poses: later.
- 2026-12-25, 499d3f9, by its author's measure, not yet reviewed: from inside, the own body is posed block for block as from outside and only the head is unseen, which still casts its shadow; 304 third-person pictures of 6 scenes that repeat do not differ from main in a pixel. At a level look with a foe in reach 12 draw-backs and guards of the five rigs show nothing and 7 hide the crosshair; 20 degrees down 13 and 10. A blow counts to 1.1 m for the sword, 1.7 for spear and shaft and 1.6 for the lance, middle to middle, and the tip is drawn at 1.4 to 1.5, 2.3 to 2.4 and 2.6 to 2.8, for everyone and before this too. check, smoke, net:hash and save:resume pass. Pictures and clips: gpc21:/scratch/agent1/horse-and-sword/scratch/own-arms/eyes/show.
- 2026-12-25, frame gate on rob1, 499d3f9 against main, four runs each scene in turns: the processor's time at the median and p99 is 2.95 / 4.49 ms against 2.98 / 4.56 (render-tiered), 5.76 / 13.06 against 5.78 / 13.24 (render-gate-follow), 11.46 / 16.98 against 11.55 / 16.70 (render-gate-crush), nowhere slower beyond the spread. The scenes are in third person: the view from inside, which adds the own body's blocks, is not timed.
- 2026-12-25, independent review of 499d3f9: in a blow and in guard the weapon stands where others see it; the eye is within 7 cm of a footman's face and 17 of a rider's; nothing seen is cut open; a scene that repeats is main's to the pixel; far surfaces flash no more with the near plane at 0.025 m than at 0.30 (741.4 and 741.8 pixels a picture at 150 m). Trial with the reaches as drawn, 4 seeds: 100 swordsmen equal 144 spearmen (181 today), 100 spearmen 144 rabble (144), 100 household guards 146 swordsmen (139); the order of the four kinds holds, spears strike no more from the second row, four tiers end 65 s after the first fallen (68), co-op 101 (95), and soldiers still close to 1.03 m with the sword (0.84) and 1.58 with the spear (1.23).
- 2026-12-25, fix round 7d16ddf, by its author: six tests hold the eye in the face, not trailing, as high on a slope as on the flat, the body's heading from inside, what of it is unseen, and the marks before it; each was made to fail by the break it guards against. The eye is now lifted by the ground the body stands on. check, net:hash, save:resume and smoke pass.
- 2026-12-25, second look by the same reviewer at 7d16ddf: merge yes. Four breaks put in by them each failed a test; every other camera is lifted as before; the chest that fills the view comes from the halt and not from a hit. Their review: drive-calls/2026-12-25d-own-eyes/review.md on the shelf.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: first person sees the own body where it is, from its eyes and without its head; arms carried ahead were tried and refused by the owner, since the weapon then seems nearer the enemy than it is; no poses for first person alone
- [ ] learning: cloth and mail patterns go by a block's true size, so to draw blocks as nearer scale the view and not the blocks
- [ ] backlog: a player in first person is not told what their blow did, since the marks that tell it hang over the avatar's head
- [ ] backlog: a standing horse turns about in one step when a foe pushes it back, since above 0.3 m/s it faces the way it moves
- [ ] backlog: a player can walk on until the eye is inside a foe's head
- [ ] learning: how near a block is to the eye is measured from the head as the walk lifts it; from a steady eye a sleeve comes and goes with each step
- [ ] backlog: a foe within a lance's reach is behind the horse's head at a level look
- [ ] learning: longer reaches alone do not keep men apart: they still walk in to about 1 m, so a weapon drawn as long as it reaches still goes through
- [ ] backlog: coming to a halt while looking steeply down, the own chest fills half the view for half a second
