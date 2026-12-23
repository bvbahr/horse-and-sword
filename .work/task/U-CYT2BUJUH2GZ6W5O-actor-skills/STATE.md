---
phase: finalize
owner:
  - BR
  - Astra
created: 2026-12-23
success_criteria:
  - Compare sourced skill models and account for every proposed skill including disputed splits.
  - Identify existing constraints, a discriminating playtest and owner choices without changing game code.
---

# task/actor-skills

## Purpose
Research actor skills and their fit with existing combat and campaign play.

## Scope
In: crwl research, BR’s draft taxonomy, transfer, practice, shared actor rules and low-cost tests.
Out: production code, approved balance or milestone scope, reopening the crossing.

## Context & constraints
New Game feedback: skills for every actor; friends may coordinate without mandatory roles. D-KFSHJL3IKMMU7E5P separates the person from kit. Preserve shared directional melee, host authority, typed content and save compatibility. Sources and study on the dert shelf.


## Next
Research delivered; a grip and weapon-family playtest is proposed separately, not scheduled.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 99a4434 society/actor-skills.md and checked actor-skills.ask.json. crwl: Mount & Blade, KCD and DF community references; Chaosium starter rules; Cataclysm proficiency docs; Project Zomboid developer plans; Fiore translations. Mapped all 22 proposed skills plus optional crossbow, craft alternatives and possible theology. Compared main 07042bd, tiers 15da1bd and soldier-record constraints. Two proposed tests, not run; no combat or balance change.
- BR’s four answers applied on shelf 4cfa308. Grip × family comparison added with the unpractised combination case. Host control changes do not transfer the acting soldier’s practice. No tests run or implementation scheduled.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
