---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A short design says what varies by troop type, by wealth and by person, how a soldier gets and keeps a look, and what it costs, and the owner has read it and answered
  - What the owner chooses is recorded, and its building is a unit or backlog item
---

# task/soldier-variety

## Purpose
A light mix of looks within a formation, designed on paper before any code: levies differ a little, retainers look alike.

## Scope
In: the design in DESIGN.md, a copy of it for the owner to read, and their answers.
Out: any code before the owner has read it; the troop tier ladder and item models (B-Y5GV7JXAMGNA3L54); reach, armour and hits, which stay the same for everyone of a troop type.

## Context & constraints
- The owner chose "a light mix, designed on paper first" on drive-calls/2026-12-22a-actor-looks: levies differ a little and retainers look alike, as in its first 830 shot (cap and short cape beside bare head and long cloak). They said earlier that they want to think variety through before any code.
- The owner's soldier-record slice (U-B4RIGQINFMGKONCQ, on its own branch) gives each person a lasting identity and an appearance seed.
- Today a face is drawn from the agent's index (client/faces.pmr), and units.json names one standing kind per unit.

## Next
Close: nothing is built from this design; the item design takes over.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The owner read the design and answered every question on drive-calls/2026-12-22c-soldier-variety (2026-12-22): three sorts, anywhere by chance, but the design is not right yet, since variety must be real gear and items come first. Recorded as D-6JB2OE7R4UTDWKBB; the work that follows is B-5VK4R2P7MUIQW2X3.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
