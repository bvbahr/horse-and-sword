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
  - 'Battles stay the same to the bit: net:hash is main''s'
  - The owner has seen the bearers strike and guard and accepted them
---

# slice/s-bearers-fight

## Purpose
Whoever faces a standard bearer sees his blows and guards coming, as with any other soldier.

## Scope
In: how each bearer's body holds the standard and a weapon, at rest, on the march, striking and guarding; a one-handed weapon for the rabble's bearer; pictures for the owner.
Out: any rule of the fight; a body a set for bearers; who picks up a fallen standard.

## Context & constraints
- The rules do not know the bearer: each client picks him (client/served.pmr#raise_standards), so he guards by his troop's shield while none is seen on him.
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
Under independent review by gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-bearers-review.md; above all whether the branch makes the spectating gate fail more often. Then a fix round if needed, and the owner's sheet: how the bearers look as they fight, the short spear of the rabble's bearer, the lean of the pole.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on s-bearers-fight (7d9151e, pushed), the author's figures, not yet reviewed: every blow and guard is posed on all bearer bodies in the three tiers; no pole or cloth in a head or body in any pose, weapons graze the body about as deep as comrades' do; net:hash is main's at ticks 900, 1800 and 3600; mise run check passes. No whole smoke run has passed: render_gate_spectate stopped with SoldierNeverTaken (12 runs by turns: the branch 4, main 1; undisturbed rounds 1 and 1), taken for the race of B-PCDNZZMLTQOVWUWB and not proven. Bars, programs, logs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/bearers/.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
