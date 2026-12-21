---
created: 2026-12-20
---

# B-OWVAOEYG3K3XGGDS Contact hits: a blow damages only what the weapon actually touches

## Why
TODO: the need or problem, and who has it.

## Done-when
- A spike reports the sim cost per tick at 5k agents in the crush and whether the hash holds on 1 and 4 threads
- The owner decides from it whether contact hits become a slice

## Notes
The owner, on the strafe sheet (2026-12-20): "i'm interested in if we can get it to become actual contact -> i.e. the spear must connect with the head in order to damage the head (or any other body part); by that, shield sizes and 'auto-covering' comes by default; lmk if that's too big refactor or perf hole?" It would replace the arcs of D-2TVDGNTQUKDEOZSP and the guard dice.
The poses are client content today (client/poses.pmr); the sim would need the weapon's path and the body parts' shapes during a blow, deterministically on host and every client, and the host would judge the avatar's blow against rewound poses. Cost per blow is small (a swept weapon against a few capsules of a few neighbours), so the risk is the refactor and determinism, not frame time.
Start with a spike: move the pose timeline into core, test swept segment against capsules for every blow of the crush scenario, and measure sim time and hash stability.
