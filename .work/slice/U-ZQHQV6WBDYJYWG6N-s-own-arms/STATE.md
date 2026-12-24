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
A design with a prototype on the branch own-arms, built on dropped-blow; then the owner's word on its pictures if more than one way holds up.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
