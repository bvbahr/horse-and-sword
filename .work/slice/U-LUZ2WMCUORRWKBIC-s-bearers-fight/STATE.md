---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - A bearer's blows and guards show on each of the bearers' bodies
  - Each bearer's body carries the standard in the shield hand and his troop's weapon in the other, shows no shield, and no pose puts pole, cloth or weapon through his head or body
  - 'The bearers'' bodies change no battle: net:hash stayed main''s when they went in'
  - The owner has seen the bearers strike and guard and accepted them
  - 'The rules know who carries each standard: he guards the front of a man without a shield, a comrade takes the standard up when he falls, and host, clients and a resumed save agree on who it is'
  - 'The rabble''s bearer carries a club and strikes with it, seen coming and stopped as any blow is, and the owner accepts his looks'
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
Two parts, both the owner's of 2026-12-24. First the rules learn who carries the standard: the host picks him, a comrade takes the standard up when he falls, every client and the save are told by the host, and he guards the front of a man without a shield. Then the rabble's bearer gets a club, a one-handed weapon that strikes, with its body and rig. A slash he blocks is drawn by what U-QNZMIGPZR4AURYXX finds for a guard without a shield. Then the owner sees him, the decision on how the bearers' rigs are made and the learning in the harvest are recorded, and it closes. The brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-bearer-rules.md.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on s-bearers-fight (7d9151e, pushed), the author's figures, not yet reviewed: every blow and guard is posed on all bearer bodies in the three tiers; no pole or cloth in a head or body in any pose, weapons graze the body about as deep as comrades' do; net:hash is main's at ticks 900, 1800 and 3600; mise run check passes. No whole smoke run has passed: render_gate_spectate stopped with SoldierNeverTaken (12 runs by turns: the branch 4, main 1; undisturbed rounds 1 and 1), taken for the race of B-PCDNZZMLTQOVWUWB and not proven. Bars, programs, logs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearers/.
- Independent review of 7d9151e: sound, nothing high. The old rigs load to the same poses to the bit; check, save:resume and a whole smoke run pass; net:hash is main's; the branch is not to blame for the spectating gate (16 rounds by turns, 4 failures each). Corrections to the author's line above: the far tier is not posed, as with comrades; the rabble bearer's point lands 1.83 to 1.86 m ahead, his comrades' 2.33 to 2.36 (the rules' reach is 1.7); a swordsman on the pole's side cuts through the pole in 34 of 164 ways and one behind there in 52 of 164. To mend: the pole leans 9 degrees back where main's leaned 5 forward, the rabble bearer's spearhead cannot be told from a stick in front, spar_bearers is not in the scenario load test. Not checked: the crush's cost. Logs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearers-review/.
- Fix round, d79cc8a (pushed), the author's figures, not yet looked at: the pole leans 2 to 3 degrees forward and 2 to 3 out; the bearer's own weapon never touches it (1.1 cm in 2 ways at the worst sway); a rabble man straight behind still meets it in 56 of 76 ways (main 24), the one behind on the pole's side in 0 (main 56); the rabble bearer's spearhead is iron and 21 cm long; spar_bearers is in the load test; net:hash main's, save:resume passes, smoke stopped only at the spectating gate.
- Independent look at the fixes, d79cc8a (2026-12-24): merge, nothing high or medium. The pole's figures hold when run again; weapons of comrades through the pole over eight places, main and now: swordsmen 49 and 59 of 1312, levies 56 and 0, riders 46 and 0, the rabble's forks 100 and 73, its spears 69 and 71 of 608. The check failed once on two core tests' time limit at a load of 41 to 50 and passed when run again. Not checked: what the bearers cost in the crush.
- The owner on drive-calls/2026-12-24c-bearers (2026-12-24): the bearers' look is good, but he blocks like a man without a shield (narrow-guard); the rabble's bearer carries a club. They were told that both need the rules to know who carries the standard, that he becomes easier to kill, and that he then fights differently from his comrades.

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
