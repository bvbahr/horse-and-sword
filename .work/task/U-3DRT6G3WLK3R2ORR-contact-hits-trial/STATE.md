---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - What a blow that follows the drawn weapon costs a tick at 5,000 men in the crush is measured on deb19, on 1 and 4 threads, and whether hash and save hold
  - A table says what each way of striking first touches, from in front, from either side and from behind, against a shield raised and at rest
  - The owner has the answer on a dert sheet, reviewed by another, and has decided whether contact hits are built
---

# task/contact-hits-trial

## Purpose
Find out what it takes for a blow to hit what the drawn weapon touches, a shield at rest included, so that the owner can decide whether the game is to work that way.

## Scope
In: a throwaway build of the contact test in the simulation, two ways side by side; its cost, its agreement between threads and after a save; what each way of striking touches from every side; a design of the steps to the game.
Out: code that goes to main; tuning; the crosshair's height (B-3KDWCCLV7T4LXUMF) and the spear that stops a horse (B-HI47ET454WA53Y3D), which the design only leaves room for.

## Context & constraints
- Branch and worktree `contact-hits-trial`, from sideways-slashes 3876781, whose strokes and guards are the ones that will hold. Its code is thrown away; the figures and the design stay.
- Balance and longer battles count for nothing against it: what changes is told, not judged.
- The crush on one thread takes 5.41 ms of its 8 at p99 on deb19 today.

### Origin
Promoted from backlog: B-OWVAOEYG3K3XGGDS Contact hits: a blow damages only what the weapon actually touches

### Why
What a player sees and what the rules decide can differ: a guard of the right way stops a blow from anywhere in its front, whether or not the drawn weapon meets the drawn shield. The owner wants them to be one: "a shield hit is a shield hit - a shield not hit is a strike let through" (drive-calls/2026-12-25l-riders-slash, 2026-12-25). Until then each drawn guard has to be posed so that it meets every blow the rules let it stop.

### Done-when
- A spike reports the sim cost per tick at 5k agents in the crush and whether the hash holds on 1 and 4 threads
- The owner decides from it whether contact hits become a slice

### Notes
The owner, on the strafe sheet (2026-12-20): "i'm interested in if we can get it to become actual contact -> i.e. the spear must connect with the head in order to damage the head (or any other body part); by that, shield sizes and 'auto-covering' comes by default; lmk if that's too big refactor or perf hole?" It would replace the arcs of D-2TVDGNTQUKDEOZSP and the guard dice.
The poses are client content today (client/poses.pmr); the sim would need the weapon's path and the body parts' shapes during a blow, deterministically on host and every client, and the host would judge the avatar's blow against rewound poses. Cost per blow is small (a swept weapon against a few capsules of a few neighbours), so the risk is the refactor and determinism, not frame time.
Start with a spike: move the pose timeline into core, test swept segment against capsules for every blow of the crush scenario, and measure sim time and hash stability.
- The owner, in the session (2026-12-26): "can we make striking/blocking contact-based without too much perf penalty? ie. the idea that an attack that strikes the shield, regardless of the shield being used in a active guard position or not, would block a strike or more generally: the game would check 'where does the sword get in contact?' and by that several datapoints could contribute to why some damage number was computed". So the spike also says what a contact can tell (the part struck, what covers it, which part of the weapon, how far into the stroke), how often a shield at rest stops a blow, and what that does to the worth of the troops.
- The owner, told that it is likely affordable and that the troops would have to be tuned again (2026-12-26): "this is a pre-pre-alpha game ; we owe no balance to anyone / the battles are too fast anyways / yes, use the next slot for a trial / and keep in mind, not all attack are frontal i.e. you might think that attacking a shield bearer with a forehand slash is always stupid, but that's only the case when being in front of the shield bearer". Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-contact-hits-trial.md; it goes before the picture's size.


## Next
The author mends what the review found (sides swapped in the tables, the recommended rule's cost, a shield the blade is already past). Then the reviewer looks at the final sheet, drive-calls/2026-12-26b-contact/contact.ask.json, and it goes to the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: following a strike tick by tick costs half of what checking it whole at the landing does
- [ ] learning: riders join the co-op battle only after tick 3000, so a shorter run shows no horse
- [ ] decision, if the owner says yes: poses and bodies become rules and belong in the content digest
