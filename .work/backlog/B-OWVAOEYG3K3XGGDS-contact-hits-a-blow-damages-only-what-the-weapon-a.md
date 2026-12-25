---
created: 2026-12-20
priority: '1'
---

# B-OWVAOEYG3K3XGGDS Contact hits: a blow damages only what the weapon actually touches

## Why
What a player sees and what the rules decide can differ: a guard of the right way stops a blow from anywhere in its front, whether or not the drawn weapon meets the drawn shield. The owner wants them to be one: "a shield hit is a shield hit - a shield not hit is a strike let through" (drive-calls/2026-12-25l-riders-slash, 2026-12-25). Until then each drawn guard has to be posed so that it meets every blow the rules let it stop.

## Done-when
- A spike reports the sim cost per tick at 5k agents in the crush and whether the hash holds on 1 and 4 threads
- The owner decides from it whether contact hits become a slice

## Notes
The owner, on the strafe sheet (2026-12-20): "i'm interested in if we can get it to become actual contact -> i.e. the spear must connect with the head in order to damage the head (or any other body part); by that, shield sizes and 'auto-covering' comes by default; lmk if that's too big refactor or perf hole?" It would replace the arcs of D-2TVDGNTQUKDEOZSP and the guard dice.
The poses are client content today (client/poses.pmr); the sim would need the weapon's path and the body parts' shapes during a blow, deterministically on host and every client, and the host would judge the avatar's blow against rewound poses. Cost per blow is small (a swept weapon against a few capsules of a few neighbours), so the risk is the refactor and determinism, not frame time.
Start with a spike: move the pose timeline into core, test swept segment against capsules for every blow of the crush scenario, and measure sim time and hash stability.
- The owner, in the session (2026-12-26): "can we make striking/blocking contact-based without too much perf penalty? ie. the idea that an attack that strikes the shield, regardless of the shield being used in a active guard position or not, would block a strike or more generally: the game would check 'where does the sword get in contact?' and by that several datapoints could contribute to why some damage number was computed". So the spike also says what a contact can tell (the part struck, what covers it, which part of the weapon, how far into the stroke), how often a shield at rest stops a blow, and what that does to the worth of the troops.
- The owner, told that it is likely affordable and that the troops would have to be tuned again (2026-12-26): "this is a pre-pre-alpha game ; we owe no balance to anyone / the battles are too fast anyways / yes, use the next slot for a trial / and keep in mind, not all attack are frontal i.e. you might think that attacking a shield bearer with a forehand slash is always stupid, but that's only the case when being in front of the shield bearer". Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-contact-hits-trial.md; it goes before the picture's size.
