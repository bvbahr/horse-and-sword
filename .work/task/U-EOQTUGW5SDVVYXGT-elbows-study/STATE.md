---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A sheet shows today's blows and guards with straight and with bending arms, and a forehand and a backhand slash with bending arms, as matched stills and clips from the follow camera and close up
  - 'The sheet says what elbows cost in blocks, limbs and posing time, measured, and what side blows would ask of the melee: aims, guards, reading them, and what the agents do'
  - The sheet's recommendations are reviewed independently, and the owner's answers are recorded
---

# task/elbows-study

## Purpose
Let the owner compare arms that bend at the elbow with today's straight ones, above all for blows from the side, before either is built into the game.

## Scope
In: arms of two parts on a branch, as far as matched stills and clips need; poses for today's blows and guards and for a forehand and a backhand slash; what it costs; one sheet.
Out: merging elbows into main, changing the melee's rules, knees. Each waits on the owner's answers.

## Context & constraints
- The owner chose elbows on drive-calls/2026-12-22a-actor-looks: "it would allow for being able to attack sideways (backhand and forehand slashes)". The sheet promised a comparison before anything is built into the game.
- A rig moves at most four limbs (client/poses.pmr#LIMBS_MOST), and a limb may be carried by another to any depth.
- L-5REH3S6WUC66HPSC: turning limbs adds no posing cost while held poses keep their matrices from load.
- L-ZNA4WP7T4X6G6O3D: a blade leads with its edge only when its block's wide side lies in the body's up-forward plane, which a slash from the side breaks unless the wrist turns it.
- The melee has two aims, high and low, taken from the view's pitch (D-PJ3KAXDGXPFP5N3U). It had four directions before; the owner stopped none of 19 blows then, when they read from bars and were guarded with arrow keys. The bodies show the blows now, so whether side aims can be read is open again, and the owner's to judge.
- Corpses name an arm as one part (content/render/corpses.json), so a bent arm also touches the cuts.

## Next
Build the arms and the poses on a branch, take the shots and clips, and write the sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Engine: a rig moves six limbs (client/poses.pmr#LIMBS_MOST), which two bending arms and what they hold need, and a blow may follow through past what it hits, tested in client/poses_test.pmr. The pose loop, the idle movement, the gait and the corpses needed no change: every arm block swings in the gait about the shoulder, so the elbow stays whole, and a corpse's cut takes along whatever the cut part carries.
- Study bodies elbow_levy and elbow_retainer, copies of look_period_levy and look_period_retainer, with rigs elbow_spear and elbow_sword for the game's four blows and two guards. The shoulders, the right hand, the weapon and the shield rest where they did; the left hand moved from beside the hip to the shield's grip. Looked at enlarged from four sides at rest, at each wind-up, in both guards and walking: no gap at an elbow, no block through another there.
- A scenario's formation may strike a blow over and over (client/stub.pmr), so a clip shows its whole movement.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
