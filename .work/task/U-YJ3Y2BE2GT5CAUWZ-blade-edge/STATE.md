---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - In close shots of the sword's chop the edge, not the flat, leads; every weapon's carry and blows checked and fixed
  - The render gate holds on gpc21
---

# task/blade-edge

## Purpose
Weapons are held so the edge leads a chop and the point a thrust, as the owner asked

## Scope
In: how each weapon a body carries lies in the hand (content/render/bodies.json): the sword's blade and cross of the swordsman, swordsman_captain and levy_swordsman, near and far forms; the lancehead of rider and rider_captain; the spearhead checked.
Out: the blows' paths (content/render/poses.json, unchanged); the lance's own blow kinds (B-XZOR64LJ37IJDHAD); the farmer's pitchfork, a tool.

## Context & constraints
Every blow of every rig is a pure pitch of the arm and the weapon about the body's sideways axis, so a blade swings in the body's up-forward plane; a blade leads with its edge only if its wide side lies in that plane. A block is a box centred on the weapon's long axis, so a quarter turn about that axis is its width and depth swapped: a value in bodies.json, with no change to client/poses.pmr or client/pose.pmr. Render content only: the sim, wire and save do not change, and net:hash stays 0xc47beb1dadc456c0 at tick 1200.

### Origin
Promoted from backlog: B-2ZZUWMDLTUPGQKL5 A chopping blade turns on its long axis so the edge leads

### Why
The owner saw the sword chop with its flat (drive-calls/2026-12-21a-chop-thrust): the blades were modelled wide across the body, so every pitched blow led with the flat.

### Done-when
- In close shots of the sword's chop the edge, not the flat, leads; every weapon's carry and blows checked and fixed
- The render gate holds on gpc21

### Notes
The owner, on the sword's chop (drive-calls/2026-12-21a-chop-thrust): "the weapon needs to be rotated along its long axis by 90 deg (maybe this is a general orientation thing for all weapons?) ie. so the edge is used in the chop". Check every weapon's orientation in hand: an edge leads a chop, a point leads a thrust, a spearhead's flat faces sensibly. Render content and posing only; the sim and hash are unchanged.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
render-gate-follow wants a verdict from a quiet host; the lead reviews; the owner judges by eye whether the edge-on sword reads from the front and at distance (Evidence's shots).

## Evidence
- The change: content/render/bodies.json turns each sword's blade and cross (swordsman, swordsman_captain, levy_swordsman; the near form's blade and cross, the far form's blade) and each lancehead (rider, rider_captain) a quarter turn about the weapon's long axis, by swapping the block's width and depth; poses.json, client/poses.pmr and client/pose.pmr are unchanged.
- Shots, before and after, of every rig's blows held at rest, half raise, wound up, landing and recovery, from a front quarter and from the weapon side (pose_sheet scenario with a close camera of four equal keys a view; tools under /scratch/agent2/horse-and-sword/U-YJ3Y2BE2GT5CAUWZ/tools/): /scratch/agent2/horse-and-sword/U-YJ3Y2BE2GT5CAUWZ/shots/
  - before_sword.png, after_sword.png, closeup_sword.png: before, the sword's flat faced the foe and its cross lay across the body, so the chop's landing led with the flat; after, the side view shows the flat and the front quarter the edge and the cross in the swing plane, at every moment of the chop. The thrust leads with the point before and after.
  - before_lance.png, after_lance.png, closeup_lance.png: the lancehead stands in the swing plane after, so the lance's chop leads with an edge too, and it lies in the pennon's plane; its thrust leads with the point.
  - before_spear.png, after_spear.png, closeup_spear_before.png, closeup_spear_after.png: the spear is unchanged; overarm and underarm both lead with the point, and the head lies flat, broad face up, as the spear is levelled, which reads as a leaf head from above and behind.
- `mise run check`: passed. `mise run smoke`: passed. `mise run net:hash`: 0xc47beb1dadc456c0 at tick 1200, 1 and 4 threads agree.
- `mise run bench:gate -- render` on gpc21 (bench/results/gate.jsonl), on a host other agents were benching on: render-tiered, render-gate and render-gate-full within; render-gate-crush voided as noisy, then within on a rerun at 16b8d1a; render-gate-follow voided as noisy three times (frame p50's spread 0.32, 0.12, 0.12 of its mean against 0.10), its medians 2.2 ms p50 and 4.8 ms p99. Its verdict is still open: rerun it on a quiet host.
- Merged in 81c6ac2 (main had added idle keys to the same lines; resolved by applying the same size swaps to main's version, counts matched exactly) and pushed. On merged main: check 52+53 pass, smoke rc 0, net:hash tick 1200 0x657a9f6485ec381b at 1 and 4 threads (unchanged, as a look-only change must leave it), save:resume 300/300 with byte-equal 2430172-byte saves at 1 and 4 threads. Lead's review: diff and close-ups looked at, edge leads every chop, crossguard across the blade's width. The look goes to the owner on drive-calls/2026-12-21c-blade-edge.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a rig's blows pitch the weapon about the body's sideways axis, so a blade leads with its edge only when its block's wide side lies along the body's up-forward plane (size [thin, long, wide]); a new edged weapon, such as the axe melee.json already names, is modelled that way in bodies.json.
- [x] learning: a camera path is a Catmull-Rom spline, so a view held by only two equal keys still drifts toward its neighbours between them (L-2PRYT3LOLVGLOTUM); a still shot needs four equal keys, and stands still between the middle two. The pose sheet's own camera (content/render/cameras/pose_sheet.json) holds each cell with two keys, as this task's first close camera did, whose shots missed the soldier in about one cell in six.
- [x] backlog: hold each pose_sheet camera cell with four equal keys, so every cell shows its soldier, and check the sheet's own shots for the gap first.

## Log
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
- 2026-12-21 swords and lanceheads turned a quarter about their long axis so a chop leads with the edge; the spear checked and kept; shots before and after
- 2026-12-21 render gate on gpc21: four benches within, follow voided as noisy three times
