---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A dert sheet shows today's soldiers beside three other looks (new proportions, an earlier-period kit anchored on about 830, mixed ranks), each in formation from the follow camera, close up and far away, under the same cameras and light
  - The looks are render content on the branch actor-looks; whatever a look would need beyond content is said on the sheet
  - The sheet's recommendations are reviewed independently, and dert check finds it sound
  - 'The owner''s answers are recorded: what is chosen as a decision, what follows as backlog'
---

# task/actor-looks

## Purpose
Let the owner compare other ways the actors could look before any of them is built. The first figures were made very simple on purpose, and the owner wants to explore further (2026-12-21).

## Scope
In: content-only studies of new proportions, an earlier-period kit and mixed ranks, on foot and mounted; matched shots; one review sheet.
Out: merging a look into main; new block shapes (cones, discs, tapers); elbows and knees; how a unit would pick variants per soldier; the troop tier ladder. Each waits on the owner's answers.

## Context & constraints
- Anchored on about 830, but not bound by it (the owner, 2026-12-21): the Sarmatian and Cataphract studies on the shelf (horse-variety/study-bodies.json) come from antiquity and are welcome beside it.
- Looks are judged first from the follow camera in a melee, where helmet tops, shoulders, shields and weapons show and faces mostly do not.
- The person stays six rigid parts (D-2LJ2I6WHLDORPTKO) in gritty_lowfi (D-ZH3RZGOSY5JDPI3L). The shader picks cloth, limb, helmet and blade patterns by block size, so a new size can lose its pattern without an error.
- The owner approved the present cloth and heraldry (cloth-and-folk sheet) and the present sword poses and guards (chop-thrust sheet), so a look that changes them says so.
- Contact hits (B-OWVAOEYG3K3XGGDS) would make body shape matter to who is hit, so proportions should be settled before it.
- Related, not consumed: B-Y5GV7JXAMGNA3L54 (soldier variety ladder), B-X5O6PS65XOFBZIEX (captains with tiers), B-RM66XOYVQ7U7MLVH (cultural mounts).

## Next
The owner answered; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Sheet drive-calls/2026-12-22a-actor-looks: reviewed twice by astra (pi), review-sheet.md beside it; studies at aff60d3. Answered 2026-12-22: kit period, build today, mix light, limits elbows ("it would allow for being able to attack sideways (backhand and forehand slashes)").

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
