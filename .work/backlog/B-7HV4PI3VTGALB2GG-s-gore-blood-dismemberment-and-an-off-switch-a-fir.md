---
created: 2026-12-20
---

# B-7HV4PI3VTGALB2GG s-gore: blood, dismemberment and an off switch, a first stab

## Why
TODO: the need or problem, and who has it.

## Done-when
- A killing blow can sever a limb or the head, by content odds per blow kind, and every client draws the same severing for the same kill
- Hits throw blood particles, and blood leaves decals on the ground and stains on the bodies (a shader), lasting as content says
- One switch per player, on their own client, turns all of it off: no blood, no severing, bodies fall whole; it changes nothing in the battle (net:hash and save:resume unchanged by it)
- The render gate holds on gpc21 with it on, in a melee and in the crush; far detail tiers draw less or none of it
- The owner judges the look on a sheet with shots, close and from the follow camera

## Notes
The owner, 2026-12-20, after s-chop-thrust (D-PVTOV3P2MKUUD6FJ): full graphic violence with a total-off switch; "an initial stab at it could be a slice after [s-chop-thrust]". M2 step 5b, before s-m2-gates so the gates measure its cost.
The host records on a falling agent which blow killed it (kind and aim, a few bits), so every client draws the same kill even for fights it only sees in sparse snapshots. The bodies are rigid blocks tagged by limb, so a severed limb is its blocks laid apart from the body. Odds per blow kind (a high chop takes a head or an arm; a thrust severs nothing) are content.
Later, not here: innards, blood on blades and gear, wounds with consequences in the rules (with equipment and armour).
Depends on s-chop-thrust (blow kinds, poses).
