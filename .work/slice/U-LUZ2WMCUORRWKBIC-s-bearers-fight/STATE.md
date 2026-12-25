---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - A bearer's blows and guards show on each of the bearers' bodies
  - Each bearer carries the standard in the shield hand and a one-handed weapon such as a sword in the other, on foot and mounted, never a spear or a lance (the owner, 2026-12-25); he shows no shield, and no pose puts pole, cloth or weapon through his head or body
  - 'The bearers'' bodies change no battle: net:hash stayed main''s when they went in'
  - The owner has seen the bearers strike and guard and accepted them
  - 'The rules know who carries each standard: he guards the front of a man without a shield, a comrade takes the standard up when he falls, and host, clients and a resumed save agree on who it is'
  - The rabble's bearer carries a club and strikes with it, seen coming and stopped as any blow is, and the owner accepts his looks
---

# slice/s-bearers-fight

## Purpose
Whoever faces a standard bearer sees his blows and guards coming, as with any other soldier.

## Scope
In: how each bearer's body holds the standard and a weapon, at rest, on the march, striking and guarding; a one-handed weapon for the rabble's bearer; that the rules know the bearer, so that he guards and strikes with what he holds (the owner's answers of 2026-12-24); pictures for the owner.
Out: a body a set for bearers; what the loss of a standard does to a company; a player who bears one.

## Context & constraints
- Until the second part is in, the rules do not know the bearer: each client picks him (client/served.pmr#raise_standards), so he guards by his troop's shield while none is seen on him.
- The rabble's weapon takes both hands (D-RAYXGI2SDTYKWK7A) and their bearer has one free.
- Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-bearers.md.

### Origin
Promoted from backlog: B-NX6T3CDVX47DO4ZX Standard bearers have no fight rig, so their blows and guards are not drawn

### Why
A soldier who bears the standard fights by the rules of his set, but nobody sees his wind-ups, blows and guards: a player who faces him is struck without a warning. (A player never bears it: client/served.pmr#raise_standards gives it to another.)

### Done-when
- A bearer's blows and guards show on each of the bearers' bodies

### Notes
From s-banners-avatars (U-CRQIJIOCENWV4TLN): content/render/poses.json has no rig for the bearers' bodies, so a bearer fights unposed. He holds the pole in his weapon hand and a shield in the other, and has no weapon to strike with: the owner chose the pole in the shield hand and the troop's weapon in the other. His guards are the shield arm's no longer, so they need poses of their own.
- A bearer wears the cap and the short cape whatever his set, and falls in his set's body: a body per set for bearers needs code, and belongs to the same work.
- The owner on drive-calls/2026-12-23c-guard-grip-cuts (2026-12-23): before the playtest, the standard in the shield hand and a weapon in the other. They were told that no shield shows on him then, and that it takes new movements for each weapon.


## Next
Two steps, by one worker, brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-bearer-swords.md. First main into bearer-rules (six conflicts; the save's format becomes 21, the handshake the next free number), all checks, one look at how the conflicts were settled, and the merge. Then the levies' and the riders' bearers get a sword in place of the spear and the lance, with a review, and pictures for the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on s-bearers-fight (7d9151e, pushed), the author's figures, not yet reviewed: every blow and guard is posed on all bearer bodies in the three tiers; no pole or cloth in a head or body in any pose, weapons graze the body about as deep as comrades' do; net:hash is main's at ticks 900, 1800 and 3600; mise run check passes. No whole smoke run has passed: render_gate_spectate stopped with SoldierNeverTaken (12 runs by turns: the branch 4, main 1; undisturbed rounds 1 and 1), taken for the race of B-PCDNZZMLTQOVWUWB and not proven. Bars, programs, logs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearers/.
- Independent review of 7d9151e: sound, nothing high. The old rigs load to the same poses to the bit; check, save:resume and a whole smoke run pass; net:hash is main's; the branch is not to blame for the spectating gate (16 rounds by turns, 4 failures each). Corrections to the author's line above: the far tier is not posed, as with comrades; the rabble bearer's point lands 1.83 to 1.86 m ahead, his comrades' 2.33 to 2.36 (the rules' reach is 1.7); a swordsman on the pole's side cuts through the pole in 34 of 164 ways and one behind there in 52 of 164. To mend: the pole leans 9 degrees back where main's leaned 5 forward, the rabble bearer's spearhead cannot be told from a stick in front, spar_bearers is not in the scenario load test. Not checked: the crush's cost. Logs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearers-review/.
- Fix round, d79cc8a (pushed), the author's figures, not yet looked at: the pole leans 2 to 3 degrees forward and 2 to 3 out; the bearer's own weapon never touches it (1.1 cm in 2 ways at the worst sway); a rabble man straight behind still meets it in 56 of 76 ways (main 24), the one behind on the pole's side in 0 (main 56); the rabble bearer's spearhead is iron and 21 cm long; spar_bearers is in the load test; net:hash main's, save:resume passes, smoke stopped only at the spectating gate.
- Independent look at the fixes, d79cc8a (2026-12-24): merge, nothing high or medium. The pole's figures hold when run again; weapons of comrades through the pole over eight places, main and now: swordsmen 49 and 59 of 1312, levies 56 and 0, riders 46 and 0, the rabble's forks 100 and 73, its spears 69 and 71 of 608. The check failed once on two core tests' time limit at a load of 41 to 50 and passed when run again. Not checked: what the bearers cost in the crush.
- The owner on drive-calls/2026-12-24c-bearers (2026-12-24): the bearers' look is good, but he blocks like a man without a shield (narrow-guard); the rabble's bearer carries a club. They were told that both need the rules to know who carries the standard, that he becomes easier to kill, and that he then fights differently from his comrades.
- 2026-12-25, bccb8a8 on bearer-rules, the author's figures, not yet reviewed: check, a whole smoke run, net:hash (1 and 4 threads agree) and save:resume pass. The battle's hash changes in every scenario since the digest now holds the bearer; without that, bench is the same fight to the bit, and eight up to tick 1800. The crush in 14 interleaved pairs: CPU time 1.000 of main, higher in 5 of 14. Trials: 100 retainers equal 181 levies, 100 levies 144 rabble, 100 household guards 139 retainers, the same on main and now. Pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearer-rules/for-owner/.
- Independent review of bccb8a8 (2026-12-25): do not merge yet. High, reproduced on four_tiers at tick 4254: a rabble bearer killed while he winds up a side blow gets his fork back and keeps the blow, and every later save of that battle is refused. Medium: neither save:resume nor net:hash plays a hand-over between different weapons. The rest holds by reading: the host alone picks him, clients and late joiners follow. Not checked: the pole's crossings in a fight, the reason given for the trial without-shield.
- The fix round (bb707a0, bc24eab, 2026-12-25, by its author, its one look under way): a fallen bearer keeps the entry he died with, on the host, the wire and in the save, and arming a man drops the blow his new weapon lacks, so the save the reviewer found is taken again; both tests fail without it. save:resume also plays four_tiers with a bearer struck down in a side blow, 1.7 s more. net:hash moved nowhere, and four_tiers gives one battle at 1 and 4 threads over 5400 ticks. His own club stays 6.9 cm or more from his pole over 211 ways. Comrades' weapons are through the pole 21.5 % of the time in four_tiers, 21.9 with the pole in main's place, 12.9 at the best of 380 places; the spearmen's bearer 9.0. check, net:hash, save:resume and smoke pass on bc24eab.
- The one look at the fixes (2026-12-25): merge, the high finding is cured at its root. The reviewer's own run over 6000 ticks of four_tiers: 88 saves over 28 hand-overs, every one restored to the same digest (the first version was refused at tick 4254). Low, left: a dead man's wind-up stays in saves, so content whose weapons' offers were edited can be refused for a corpse, as before the branch. check, net:hash, save:resume and smoke pass on 23410c6.
- The owner on drive-calls/2026-12-25b-bearers-club (2026-12-25): the club's look is good; it hits as hard as the fork ("we will introduce damage types at some point, in which case it's blunt"); comrades' weapons through the pole stay as they are. On drive-calls/2026-12-25f-rider-parry, asked how far a mounted bearer swings his spear to parry: "the standard bearer shouldn't wield a spear. He should wield a 1h weapon such as a sword".

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: how the bearers' rigs are made: a rig may be like another without some of its limbs, and one bearer serves both troops with swords
- [ ] learning: the units loader accepts a body that no rig moves, so only a test over the shipped units finds a bearer whose blows are not drawn
- [ ] backlog: the rider's pole has no rest, its foot hangs beside the horse; the crush cost of the bearers is not measured; the far form shows no weapon
- [ ] decision: the bearer is an entry of the unit table and not a flag, and the host picks him; it replaces the half of D-S472IJSU3DWRUARW that lets each client pick
- [ ] learning: a battle filmed with --shots needs a slowed clock, since one picture takes about half a second to write
- [ ] backlog: the trial without-shield hangs on one early death and on the commander's limit of 1.25
- [ ] backlog: the odds of severing belong to the kind of blow, so a club cuts off a head as a sword does
- [ ] backlog: a client that joins later sees an already fallen bearer as an ordinary comrade
- [ ] backlog: when a player moves on from a fallen avatar the host arms that body as a soldier again, so a late joiner sees a soldier where the others see a captain
