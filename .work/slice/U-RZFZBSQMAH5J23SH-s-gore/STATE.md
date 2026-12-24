---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A killing blow can sever a limb or the head, by content odds per blow kind, and every client draws the same severing for the same kill
  - Hits throw blood particles, and blood leaves decals on the ground and stains on the bodies (a shader), lasting as content says
  - 'One switch per player, on their own client, turns all of it off: no blood, no severing, bodies fall whole; it changes nothing in the battle (net:hash and save:resume unchanged by it)'
  - The render gate holds on gpc21 with it on, in a melee and in the crush; far detail tiers draw less or none of it
  - The owner judges the look on a sheet with shots, close and from the follow camera
  - The switch is a checkbox on a game options screen, and the choice lasts between runs
---

# slice/s-gore

## Purpose
The first stab at full graphic violence (D-PVTOV3P2MKUUD6FJ): blood, dismemberment by the killing blow, and one switch per player that turns all of it off.

## Scope
In: the host's word on each kill (t-killing-blow), corpses and severing (t-corpses), blood (t-blood), the switch.
The owner's answers on drive-calls/2026-12-22b-gore (2026-12-22): the blood stays as it is; the spray gets stronger; a chop severs in about 10% of its kills, "so when it happens, it's a bit special"; legs may still be cut, in about 5% of an underarm's kills (in chat, after the sheet); cut faces show darker flesh with bone in the middle; the fallen horse is fine; the switch moves from F5 to a checkbox on a game options screen made with the UI toolkit (t-options).
Out: innards, blood on blades and gear as gear, wounds with consequences.

## Context & constraints
The battle must not change by it: net:hash ends in 0x657a9f6485ec381b.

### Origin
Promoted from backlog: B-7HV4PI3VTGALB2GG s-gore: blood, dismemberment and an off switch, a first stab

### Why
The owner wants full gore, and a way for a player who does not to be rid of all of it.

### Done-when
- A killing blow can sever a limb or the head, by content odds per blow kind, and every client draws the same severing for the same kill
- Hits throw blood particles, and blood leaves decals on the ground and stains on the bodies (a shader), lasting as content says
- One switch per player, on their own client, turns all of it off: no blood, no severing, bodies fall whole; it changes nothing in the battle (net:hash and save:resume unchanged by it)
- The render gate holds on gpc21 with it on, in a melee and in the crush; far detail tiers draw less or none of it
- The owner judges the look on a sheet with shots, close and from the follow camera

### Notes
The owner, 2026-12-20, after s-chop-thrust (D-PVTOV3P2MKUUD6FJ): full graphic violence with a total-off switch; "an initial stab at it could be a slice after [s-chop-thrust]". M2 step 5b, before s-m2-gates so the gates measure its cost.
The host records on a falling agent which blow killed it (kind and aim, a few bits), so every client draws the same kill even for fights it only sees in sparse snapshots. The bodies are rigid blocks tagged by limb, so a severed limb is its blocks laid apart from the body. Odds per blow kind (a high chop takes a head or an arm; a thrust severs nothing) are content.
Later, not here: innards, blood on blades and gear, wounds with consequences in the rules (with equipment and armour).
Depends on s-chop-thrust (blow kinds, poses).


## Next
Every criterion holds: finalize and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Merged build: check, every part of smoke, net:hash and save:resume pass. The render gate is owed: gpc21 is loaded, so s-m2-gates takes it. Sheet: drive-calls/2026-12-22b-gore.
- On main as ca01bb9, 2026-12-22: check, net:hash, save:resume and every part of smoke pass. The part look lost its scripted orders once, squeezed beside the others, and passed alone (B-QSCQIX5LHZMABM4G). Left: the owner's word on the options screen, and the render gate, which s-m2-gates takes.
- The owner accepted the options screen on 2026-12-22, so every criterion holds but the render gate with gore on.
- 2026-12-23, deb15.lan's graphics chip cannot judge this: 238 ms a frame at the median for 5,000 soldiers at 1920x1080, against a limit of 16.67 ms (L-WIQTFDSEZWY7XQXT).
- Frame gate, client bd4dd7e, 2026-12-24 (D-BVLTGV3LTDOXIAG7: processor on rob1.lan, card on gpc21), 5,000 soldiers at 1920x1080 against 16.67 / 33.3 ms: in a melee round the player's figure (render-gate-follow) 5.98 / 13.19 ms, in the crush 11.49 / 16.77. Records: bench/results/gate.jsonl. A bench draws all the blood and severing unless told otherwise (client/choices.pmr#DEFAULTS), and the runner does not tell it. With distance less is drawn: no spray beyond 60 m, no splats beyond 140 m, no pools beyond 260 m (content/render/blood.json).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
