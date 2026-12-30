---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A few creatures of our own stand and move in the running client, made from content alone as far as the engine allows, and the owner has pictures and clips of them beside soldiers
  - The owner has a list of what the engine lacks for such a mod, in the renderer, the poses, the battle and the mod stack, each with its size
  - The owner has chosen on a dert sheet what to go on with, and it stands in the backlog
---

# task/fantastical-creatures

## Purpose
Find how a mod could bring fantastical creatures into the game: how they are modelled from our rigid blocks, how they move and fight, and how they look at home in gritty_lowfi beside the men of around 830.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
The owner leans (2026-12-30) towards a separate game for the creatures, not a mod of this one: battles like Total War with the feel of Heroes of Might and Magic 3 and 4, where Horse and Sword is a mount and blade type of game. Not settled. Until the owner says: finish the models on the branch creatures as a study of what the block bodies can do, fight them in the headless trials, and put no creature work in this game's backlog.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The battle takes a creature from content alone, tried on a throwaway copy with the headless trials (2026-12-30): a foot fighter twice a retainer's size, 900 health and 40 damage, chop only, loads, strikes by its drawn weapon and 100 of them equal 748 retainers (742..752, 2 seeds, both sides).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a body of 0.9 m radius or more is refused by the content check, because every weapon down to the cudgel (1.3 m) must reach from centre to centre; blows drawn for a man pass over a man when the body is twice the size, and the check says so (moved to fantastic-battle, where this task goes on)
- [x] backlog: reckon a weapon's reach to the edge of the body it hits, so that a body wider than 0.85 m can be in a battle (moved to fantastic-battle, where this task goes on)
- [x] backlog: a reach per blow of a weapon, blows no guard stops, weight in pushing, and body parts of a four-legged fighter without a rider (each small; group by the owner's choice) (moved to fantastic-battle, where this task goes on)
