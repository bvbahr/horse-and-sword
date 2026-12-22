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
awaiting: owner
awaiting_since: 2026-12-22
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
Hold: The owner answers drive-calls/2026-12-22e-elbows/elbows.ask.json on the shelf: elbows or not, what a sword's side blow is, and whether the spear gets one

Read the owner's answers on drive-calls/2026-12-22e-elbows/elbows.ask.json (shelf) and build what they choose: elbows for every body, and the kind of side blow. The study's scripts and content are in gpc21:/scratch/agent2/horse-and-sword/U-EOQTUGW5SDVVYXGT/study.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Engine: a rig moves six limbs (client/poses.pmr#LIMBS_MOST), which two bending arms and what they hold need, and a blow may follow through past what it hits, tested in client/poses_test.pmr. The pose loop, the idle movement, the gait and the corpses needed no change: every arm block swings in the gait about the shoulder, so the elbow stays whole, and a corpse's cut takes along whatever the cut part carries.
- Study bodies elbow_levy and elbow_retainer, copies of look_period_levy and look_period_retainer, with rigs elbow_spear and elbow_sword for the game's four blows and two guards. The shoulders, the right hand, the weapon and the shield rest where they did; the left hand moved from beside the hip to the shield's grip. Looked at enlarged from four sides at rest, at each wind-up, in both guards and walking: no gap at an elbow, no block through another there.
- A scenario's formation may strike a blow over and over (client/stub.pmr), so a clip shows its whole movement.
- The shots, the clips and a draft of the sheet (elbows.ask.json) are in the unit's scratch folder, sheet/: each of today's blows straight beside bent at wind-up, mid-strike and landing, close by and over the ranks; both guards of both weapons; the forehand and the backhand slash, straight and bent; a side blow with the spear; a foe striking at the player, from behind the avatar and from its eyes. Stills are under 660 kB, clips under 2.5 MB. The slashes and the spear's side blow are made by the study's scripts beside them (study/), not by content of this branch.
- Straight arms can slash from the side as well: the wrist turns the blade's edge forward on either arm. Elbows make the blows and guards look like a body's; over the ranks the two look nearly the same.
- Costs, optimised build, 5,000 agents in a melee at 1920x1080, ten straight and bent pairs taken in turn: 26 near blocks a levy for 24 and 33 a retainer for 31, six limbs at most for four, nothing more at the middle and far tiers. Posing p50, lowest run: 5.37 to 5.73 ms with the tiers, 7.75 to 8.11 ms with every soldier in full; by pair, the median is 8 and 3 percent more. Frame p50 with the tiers, lowest run: 6.01 to 6.42 ms. Others used the host during all of these; later tries, half an hour in all, never found it quiet, so the times are rough (posing, bent against straight, ran from -38 to +70 percent by pair).
- Side blows and the melee: two more aims fit the wire (four bits each for a swing and a guard) and the save, but change what the numbers mean, so both versions would rise. In the crush of 5,000 without a client, three seeds each, four aims for every weapon felled about 10 percent more in the first 600 ticks than today's two (2,012 to 2,039 against 1,821 to 1,861), and a wind-up of 450 ms took that back (1,848 to 1,858). A sweep at the sword's reach of today would find a second foe in the arc for 43 percent of the sword blows of the co-op battle and 64 percent of the crush's.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a blow drawn between two poses turns each angle by itself, so the same end pose written with other angles sweeps another path; choose the angles (and the side the elbow points to) for the path of the edge or the point, not for the end pose alone.
- [x] learning: the client draws at most 60 frames for each second of battle when it takes shots, so a clip at a quarter of the speed shows each frame for 67 ms, and shots asked for closer together do not come.
- [x] learning: a sword's reach of 1.1 m still holds a second foe for 43 percent of the co-op battle's sword blows and 64 percent of the crush's, since soldiers in a fight stand closer than their files; a blow that hits all in its arc would shorten battles unless it is capped or weaker.
- [x] backlog: from the follow camera at its first distance the player's own avatar hides a foe's low blow through its wind-up (a thrust wholly, an underarm but for the spear's tip), with straight and with bent arms alike, so only the high ones can be read in the 300 ms; a camera over the shoulder, or a mark for a low blow, would mend it.
- [ ] backlog: if the owner says yes to elbows, give them to every body that fights (foot, riders, avatars), with their rigs' blows and guards and their corpse builds; the two study bodies and rigs are the start, and the study's scripts work out the angles.
- [ ] backlog: draw a high sword blow as a chop, a forehand or a backhand in turn (looks only), if the owner chooses it: several blows for a kind in poses.json, picked from the agent and the tick the blow lands.
- [ ] backlog: a soldier who sees a guard strikes at the first aim the guard leaves open (core/battle/melee.pmr#pick); with more than two aims it must draw among the open ones, or one side is struck far more often.
