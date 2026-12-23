---
phase: finalize
owner:
  - BR
  - Astra
created: 2026-12-24
success_criteria:
  - Show comparable sword and smith histories from first practice to mastery and isolate what a sale proves.
  - Verify the interaction and gather owner input on boundaries without settling production values.
---

# task/learning-paths

## Purpose
Explore how use, independent practice and master instruction develop proficiencies across combat and trades.

## Scope
In: standalone dert playtest of proficiency ranks, evidence and instruction. No production code, rates, new milestone or final skill taxonomy.
Out: economy, full combat simulation and formal guild recognition.

## Context & constraints
D-7L52R77YM5E56AE5 and D-KFSHJL3IKMMU7E5P: practice belongs to the acting person, not their gear or controller. BR provisionally proposes self-taught Novice, higher ranks through real use, normally faster with a master, and smithing evidenced by sales.


## Next
Study delivered. Domain-specific challenge criteria and practice accounting remain future work.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 9e2a3f1 society/Apprentice.html, apprentice_test.py and checked apprentice.ask.json. BR proposed Novice by self-study, real work to reach higher ranks, faster with a master. Compressed outcome replay, not game balance. Chromium 360/1280 verified both lives, independent practice, paid/landed and service/defence replays, failure cap, instruction, Master, undo and reset. No production changes.
- BR’s buyer=both, tutor=assist and rank=challenge answers applied on shelf 175c959. Primary replay already matches these boundaries. No new rates or implementation approved.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
