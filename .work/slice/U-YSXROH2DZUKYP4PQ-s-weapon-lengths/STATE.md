---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - A blow counts as far as its weapon is drawn reaching, for every weapon, for soldiers and players alike, on the host, in a client's own prediction and after a save
  - Soldiers make use of their weapon's length. Each kind fights from near the end of its reach while there is room, and does not walk in until the bodies touch
  - No side of an even battle wins for where it stands, and no more men with a foe in reach stand idle than today; what the four kinds are worth against each other is reported, not held to a band (the owner, 2026-12-26)
  - The mounted standard bearer wields a one-handed sword instead of the lance, reaches a foe with it from the saddle by the rules, and leans into the blow if that can be drawn well (the owner, 2026-12-25)
  - A frame and a host's tick stay within the agreed limits
  - 'Look (owner): the owner has seen a battle before and after, knows how much longer it lasts, and accepts it'
---

# slice/s-weapon-lengths

## Purpose
What a player sees of a weapon is what happens: it wounds as far as it is drawn, and men stand where their weapons are of use instead of chest to chest. Seen from the soldier's own eyes, a blade that goes through a man without harm is plain to see.

## Scope
In: reaches as drawn; soldiers who fight at the length of their weapon, by their brains (D-PQKRP7TP742ZRI5A), on foot and mounted; the balance this upsets, the four tiers' closer layout among it.
Out: other poses or shorter weapons, which the owner did not choose; damage types; ranged weapons.

## Context & constraints
- A formation places its men, a fighter closes on his foe up to a share of his weapon's reach, and overlapping bodies push each other apart (core/battle/sim.pmr#steer_agent). Nothing gives ground, and nothing keeps those behind from pressing on.
- A player's client predicts its own avatar by the same step and pushes (core/net/predict.pmr), so a rule that moves avatars has to be known there too.
- The steps between the tiers were tuned on today's press: 100 retainers to 177 levies, 100 guards to 155 retainers, 100 levies to 155 rabble.
- A trial battle ends by the game's own rule, with sides swapped and several seeds (L-BVZMMVXKEBYLNDCQ), and its figure holds only for the combat it was run in (L-5CV3Z6RFD5GP4DI7).

### Origin
Promoted from backlog: B-JD6DGF6WOHYWYBYL Fighting men stand chest to chest, where no blade has room

### Why
Half the sword's stopped blows are struck from less than 80 cm, which is two bodies touching. A 90 cm blade has no room there, so chops and stabs go through the shield however they are posed, a stopped one cannot be shown stopping, and a stab is hard to see coming.

A longer reach does not part the men: with the sword's reach at 1.1, 1.4 and 1.6 m the median distance is 80, 80 and 85 cm in crush_1k (coop 78 cm at 1.1, 101 at 1.4), as the press behind pushes them together. At a metre and more a stopped cut reads: the blade is in the man in 2 to 4 % of stopped sword blows, against 22 to 52 % closer in (U-WHTJLQCFA5OJYVJM, step 4).

Keeping a distance changes the fight itself: who is in reach, how fast a line gives way, how long a battle lasts.

### Notes
- The owner on drive-calls/2026-12-25d-own-eyes (2026-12-25), weapon-reach, the rule gives way and not the drawing: "the soldiers must start leveraging the weapons' length - i.e. not automatically just stand as close as possible. However, this ties into the computer Brain work that runs in parallel". That answers the older question whether men keep an arm's length (drive-calls/2026-12-24b-arms-length), and goes further than its one distance for all.
- Middle to middle a blow counts to 1.1 m for the sword, 1.7 for spear and shaft, 1.6 for the lance; the tip is drawn at 1.4 to 1.5, 2.3 to 2.4 and 2.6 to 2.8.
- Ways to try: a fighter with a foe closer than an arm's length gives ground if there is room behind; those behind stop pressing on a man who fights; or both.
- The owner on drive-calls/2026-12-23c-guard-grip-cuts (2026-12-23): try it, and show them both side by side: two battles, with the fallen and the length of each. Nothing changes in the game until they have seen it. Before the playtest.
- Reaches as drawn, tried alone (2026-12-25, 4 seeds, before the brains): 100 swordsmen are worth 144 spearmen (181 then), 100 spearmen 144 rabble (144), 100 household guards 146 swordsmen (139), and men still walk in to 1.03 m with the sword (0.84) and 1.58 with the spear (1.23), so the longer weapon still goes through the man.

## Next
Steps 3 to 5 of DESIGN.md (slowing, room for the weapon, riders who leave) and the look's missing tests are being written on the branch weapon-lengths (2026-12-26; brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-weapon-lengths-room.md). Slowing and room ship with neutral values and go to main after their review, once every scenario ends as before to the bit; the riders' step changes the co-op battle and stays on the branch. With the design's values set, the tick is timed on deb19 before the rules are settled.

The reaches (step 2) wait for the redrawn slashes of U-P7F76QUE26HVGLCS, and for the weapons' shapes in the rules if the owner says yes to contact hits (U-3DRT6G3WLK3R2ORR). Only then are the values set, the owner plays the branch, and steps 6 to 8 follow.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The trial on the branch (0d1133a to 0729ca5, 2026-12-24), by its author's measure, not yet reviewed: a company with arms_length_m (1.05 m) gives ground to any nearer foe, and a man out of reach waits behind a comrade nearer the foe. four_tiers, mean of 8 battles (4 seeds, sides swapped), today then arm's length: median distance of a sword blow 0.80 and 1.05 m; under 80 cm 48.3 and 0.0 %; stopped 11 and 21 %; fallen 60 s after the first 566 and 328, in the end 664 and 663; length from the first fallen 73 and 130 s (coop 130 and 254, crush_1k 48 and 79). Retainers against levies 177 and 221, which leaves 150 to 200. Men who tremble 7.0 and 3.3 %, but 9.4 and 13.2 in crush_1k. The largest cause of today's press is comrades pushing a man already in reach. With the rule off net:hash is main's. check, net:hash, save:resume and smoke pass. Pictures, clips and logs: gpc21:/scratch/agent1/horse-and-sword/scratch/arms-length.
- The independent review (2026-12-24, 72 battles each way of four_tiers and 12 of coop): the rule does what it says, is deterministic and leaves main's battles as they are to the bit; median sword blow 0.80 and 1.05 m, stopped 11.1 and 21.6 %, fallen after 60 s 562 and 324, in the end 660 and 665, length 73 and 133 s, coop 134 and 254. The battle is longer because 225 men have a foe in reach where 380 had, not because blows fail. Corrected: the author's cost was timed before the armies met; steering is 9 to 18 % dearer with the rule off and 20 to 30 % with it on, against main (a loaded host, separately built). A standing player is not safer but left out: 0.65 foes in reach where 1.60 were, none for 20 s in 3 of 8 runs. New: in the even battle at arm's length the west wins 54 of 72 by 4 fallen of 336, cause unknown, and nothing of the sort on main; 8 % of the men in reach stand idle, 1.2 % today, nearly all with a target out of reach while another foe is in it. Logs: gpc21:/scratch/agent1/horse-and-sword/scratch/arms-length-review/logs.
- 2026-12-25: the fluid formations came to main (18c205e) and move men into contact otherwise. All figures of the trials above, the owner's clip among them, are from before; the branch conflicts in core/battle/content.pmr, core/battle/sim.pmr and companies.json. After a yes everything is measured anew before a value is tuned.
- The owner on drive-calls/2026-12-25g-level-slashes (2026-12-25), rider-bearer: he gets his sword with the weapon lengths, and "maybe he can lean when striking with the sword?". Today the rules refuse a reach under 1.4 m on a horse; his sword is drawn reaching 1.41 to 1.50 m without a lean. The patch: gpc21:/scratch/agent1/horse-and-sword/scratch/bearer-rules/rider-sword.patch.
- The design is written (2026-12-25), not yet reviewed: gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths/DESIGN.md, with a trial's code, values, logs and pictures. Reaches as drawn, held to the drawing by a check at load; each brain says in shares of his own weapon how far off he fights; men no longer walk into comrades and hold against the push behind; a man whose foe is out of reach takes one who is in it. The trial, today and after, the designer's figures: sword's median blow from 0.80 and 1.25 m, spear's 1.35 and 2.06; steps 176, 147, 140 and 167, 162, 181; idle with a foe in reach 6.05 and 1.10 % in coop; coop 102 and 136 s, riders left about 320 and 95 of 400. Its own bounds broken: a player 3 m off has fewer foes, one at 1.5 m is struck five times as often; men turn about more often.
- Independent review of the design (2026-12-25): build it with changes; gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths-review/REVIEW.md. Distances, idle men, the three steps (167, 162, 182), sides, digests and lengths hold on other seeds. High: round a standing player a foe is nearer than 0.9 m 84 % of the time (today 78), since men keep their distance only from the one they aim at; the riders die of the design (82 to 124 of 400 left, today 295 to 329), as a spear now reaches 1.3 m past a horse and the battle is 40 % longer, and not of the commander's timing; reaches stand at the short end of what is drawn, so a thrust is seen up to 0.31 m in an unharmed man. Medium: a player in the levies' rank is struck four times as often; the co-op battle changes its winner; kits by place are not needed; the bearer's sword must wait for his lean, or it kills men it passes over; four values a brain do for seven. Not checked: the host's tick.
- The design after its fix round (2026-12-25, gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths/DESIGN.md, its bounds with it), the designer's figures, the look at the fixes under way. A man on foot keeps 1.4 m clear of every foe, not only his own; four common values in tuning.json instead of seven a brain, main's digest with their neutral values in 14 of 14 scenarios; reaches sword 1.55, spear 2.5, fork 2.4, lance 2.85, club 1.3 m, blows aimed inward. The nearest foe under 0.9 m of a player in the front rank 0 to 0.3 % of the time (today 57 to 90); swords strike from 1.31 m, spears from 2.11; steps 160, 161, 169; sides fair (27 of 48); coop 118 s (101), the attackers win 8 of 8 by 226 men (118); riders left 289 to 320 of 400 (280 to 334) once they break off after a second. Missed of the bounds set before: spears against swords 0.77 of the reach (0.80), blows at a player who keeps his place among the retainers 2.9 times today's (2), turning about in crush_1k twice today's (1.5), steering just after contact in crush 1.13 to 1.24 (1.15); the tick on deb19 is expected at 7.2 of 8 ms.
- The look at the fixes (2026-12-25, fable, own tools and seeds; gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths-review): build it with changes, nothing at medium or above open. Confirmed: the nearest foe under 0.9 m of a player in either front rank 0 to 0.5 % of the time (today 60 to 97); a player who keeps his place takes 1.16 times a comrade's blows. Changed: the sword reaches about 1.50 m by the rule with the approved side cuts; the attackers' larger lead in coop comes from the riders who leave. On main beca2c5, with the army commander's new plans, eight seeds each: coop 102 s today, 122 with the trial and the lance at 13; the attackers win 8 of 8 by 104 and 189 men; riders left 296 to 328 and 292 to 321. The server's tick with the trial and 5,000 men on deb19, bound 8 ms p99: crush 6.02 ms, coop 3.72 (gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths-main/logs).
- Step 1, the look, f399704 on weapon-lengths (pushed, 2026-12-25), by its author, bounds first (gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths-build/), not yet reviewed: look_every_ms ships at 0, and with it all 18 shipped scenarios end as on main, digest, tick, winner and losses, at 1 and 4 threads; crush on deb19 p99 5.42 and 5.40 ms at 1 thread (main 5.41, 5.40), 1.85 and 1.86 at 4 (1.83, 1.84), the median at 4 threads about 1 % slower, unexplained. With 100, seeds 1 to 4: idle with a foe in reach 2.5 to 0.8 % in four_tiers and 5.9 to 1.3 in coop; four_tiers' winner from west in all four to two each; coop east in all, 110 s for 101, riders left 267 to 286 of 400 for 308 to 333; crush p99 5.61 and 2.13 ms. A man in a company's fighting ranks takes nobody outside the disk round his slot, whom he would let go on the next tick. check, net:hash, save:resume and smoke pass.
- Independent review of f399704 (2026-12-25): nothing above low, merged with the value at 0. By reading and by run: with 0 one compare more for each man and main's battles; with 100 the same at 1 and 4 threads in six scenarios on two seeds; the disk is company_target_of's own. Low, for the step that sets the value: 100 not before the riders' cure, as it alone costs coop about 40 of 400 riders; no test holds the disk, that riders do not look, or that 1 to 33 ms come to a tick; the look adds 0.2 to 0.3 ms to the crush's p99.
- The owner, in the session (2026-12-26): no band for what the troops are worth against each other ("drop it and just report the numbers"), and "the battles are too fast anyways". That settles two of the sheet's eight questions: damage (no tuning of the sword and the long mail to keep the steps; DESIGN.md's tuning falls away but for what a player feels) and coop (that the battle gets longer and the attackers' lead larger is all right). The other six still wait.
- The owner on drive-calls/2026-12-25j-weapon-lengths (2026-12-26): distance, front rank, longer co-op, the sword at 10.5 and the long mail at 4.3, the rabble's spear 17 cm forward and the closer layout of the four fights: yes. Aim, no choice, but: "the attack (peak striking point) should go where the cross hair is". Riders: they strike and ride out, and the lance stays at 18; with it: "a spear hit in the opposite direction of travel should stop a horse(man) dead in their tracks".

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: bench:gate --compare does nothing for the sim gate and says nothing; the runner should refuse it there or measure both
