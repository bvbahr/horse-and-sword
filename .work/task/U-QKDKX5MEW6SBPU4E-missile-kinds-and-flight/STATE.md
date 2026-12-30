---
phase: execute
parent: U-7JYCORBLMYU3K643
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - Content.load reads missiles.json into Content.missiles, hashed, and refuses every bad value, an unknown missile on a ranged item or quiver, an unknown kill kind, and a launch the drag would turn round, naming the key
  - ballistics steps a missile from a quantised launch with + - * / and sqrt alone, and says where in the tick it leaves the air by the ground or the field's edge
  - net:hash stays 0x34a5b8fbf1cdd8de and mise run check passes
---

# task/missile-kinds-and-flight

## Purpose
Give missiles their numbers as content and their flight as one pure function, which the host and a client can both run and agree on.

## Scope
In: `content/battle/missiles.json`, its loader, the checks of `Content.load` across documents, `core/battle/ballistics.pmr`, and the fixtures that name missiles.
Out: anything that launches a missile, the contact test (`U-DNY5B57CVQO7XUZZ`), bows in the shipped items.

## Context & constraints
- `core/save/` belongs to `U-LNAQXX26NWDSTRH3` (contact-save-v31), whose tests also name missiles in their fixtures: make those load without an edit there.
- The held branch `mounted-bearer-sword` changes `core/battle/{contact,content,forms,reach}_test.pmr`, so new tests go in files of their own.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
