---
status: accepted
importance: structural
date: 2026-12-23
read_if:
  - you change the ways of striking or guarding, blow kinds, weapons or how a player picks among them
  - you change how soldiers pick a blow
refs:
  - client/pick.pmr#take
  - core/battle/melee.pmr#picked_by
  - core/battle/melee.pmr#struck_at
  - core/battle/melee.pmr#pick
supersedes:
  - D-PJ3KAXDGXPFP5N3U
---

# D-4M2QJZLUTD2U3WPN A flick of the mouse picks the way of a blow and of a guard, and a weapon offers a blow kind per way

## Context
The owner chose four ways to strike and to guard on drive-calls/2026-12-22f-four-aims, picked as the genre does it: "just a small movement of the mouse in a direction changes the direction", for blows and guards alike. Aiming by the view's pitch has room for two ways, and ties what a player strikes to where they look.

## Decision
- The way of a blow and of a guard is picked by how the mouse moves, not by where it points, and stays until another is picked. Which direction picks which way, and how far and how fast a flick is, is content.
- The hand's way back after a flick picks nothing.
- A blow may change way until it is let go. A weapon that lacks the way picked strikes the last picked one it offers; the guard keeps a way of its own.
- The sim, the wire and the save carry the way alone. What kind of blow it is, is what the attacker's weapon offers there, and which guard stops a kind is content.
- A soldier strikes, by a chance in content, a way the guard it faces leaves open, each open way alike, and otherwise any its weapon offers.

## Why
- A flick leaves the fingers that step free, so a player dodges with any guard up; keys for the ways would take them.
- The same movement turns the view, so without swallowing the way back, bringing the crosshair back to the foe would undo the pick.
- Changing until the release lets a player be tricky, which the owner wants to try and may take back.
- The attacker's weapon already decides the kind, so sending it would only add layouts to keep.
- A soldier that sees the open way punishes a stale guard.

## Consequences
- Turning after a foe who runs past also picks a side.
- The numbers of the flick and the chances are the owner's feel call, in play.
