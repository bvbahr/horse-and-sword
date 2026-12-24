---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - In first person the player sees their own arms, weapon and shield, posed by the same blows and guards as everyone sees
  - 'At a level look, the player can tell each way they draw back and each guard they hold from the view alone: sword and shield, sword alone, both hands on a shaft, and mounted'
  - The first-person eye is where the avatar's body has its head, on foot and mounted
  - Third person and every soldier look as before, and a frame costs no more than before within what the frame gate can tell
  - 'Look (owner): the owner accepts the first-person view from clips or by playing'
awaiting: owner
awaiting_since: 2026-12-24
---

# slice/s-own-arms

## Purpose
A player who fights in first person sees nothing of their own blow or guard, since the plates that told of them are gone and their body is not drawn. The owner chose to draw their own arms, shield and weapon, posed as for everyone, over a mark at the crosshair (drive-calls/2026-12-21a-chop-thrust, "first-person").

## Scope
In: the avatar's own arms and what they hold in first person, on foot and mounted, and the height of the eye.

Out: new blows, guards or bodies; third person; a field of view the player sets.

## Context & constraints
- "Posed as for everyone": the poses of content/render/poses.json are the only source; no set of poses for first person alone, since every new weapon would then need two.
- The question put to the owner said it plainly: from inside the head the shield and weapon are mostly out of view. A true eye alone may not meet the second criterion, so the design has to say what it changes to meet it, and what that costs.
- Violence, stains and gear are drawn on the player's own arms as on others.
- The branches spectate-gate-races and fluid-formations, which wait for the owner, change client/main.pmr and client/served.pmr; keep the change small there.

### Origin
Promoted from backlog: B-WCFVO3F2RVRYJ6GW First-person melee needs its telegraph in view, with B-37GUJ4FRR6N7AC5J First person sees from the avatar's body, mounted too

## Next
Hold: the owner judges the look on drive-calls/2026-12-24d-own-arms: forearms alone (6afcbad) or whole arms (8febef3), and whether three poses of a two-handed shaft change for everyone

After their word, in order: bring in main once a-dropped-blow-settles is merged (the same loop in client/pose.pmr#pose), write the three tests DESIGN.md names, take the frame gate on a quiet host, then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, prototype at 8febef3: with a true eye four poses show nothing; carried 0.5 m ahead every draw-back and guard of all five rigs shows at a level look, the two most alike of a rig differing in 7 to 10 % of the view (0 to 2.3 % with a true eye). 37 third-person pictures of 5 repeatable scenes do not differ in a pixel. mise run check, smoke, net:hash and save:resume pass. The frame's cost is not settled: 8 pairs on a loaded host tell only that no large rise is there.
- 2026-12-24, forearms alone at 0.6 m (6afcbad): no two poses of a rig differ by less than 2.6 % of the view (0 to 2.3 % with a true eye, 7.4 % with whole arms at 0.5 m); the arms cover 16 % of it in the shaft's overarm draw-back against 44 %. The 37 third-person pictures do not differ in a pixel; check, smoke, net:hash and save:resume pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the own arms are everyone's poses carried ahead of a true, steady eye; no poses for first person alone
- [ ] learning: cloth and mail patterns go by a block's true size, so to draw blocks as nearer scale the view and not the blocks
- [ ] backlog: a player in first person is not told what their blow did, since the marks that tell it hang over the avatar's head
- [ ] backlog: a standing horse turns about in one step when a foe pushes it back, since above 0.3 m/s it faces the way it moves
- [ ] backlog: a player can walk on until the eye is inside a foe's head
