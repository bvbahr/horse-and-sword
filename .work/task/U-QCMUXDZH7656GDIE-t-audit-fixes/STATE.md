---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-20
success_criteria:
  - Every stale or partly-right statement listed in drive-calls/2026-12-20b/audit.md (and its reports/) is corrected in the non-cornerstone records, empty refs filled where code holds the subject
  - The three cornerstones' text is corrected as the sheet's cornerstone-text question says, without changing what they decide, and a backlog item exists for an absent player's party
  - content/bench/benches.json gives pass/fail limits to the crush render bench only, the march path reports without them, and D-4RELTDOUQEOXWSWY says so, naming crush_close's use by the crush_1k laptop check
  - D-M3YZU7M3PKAOCSG2 and D-BL4EQ7G7ZG3F3M3I say battle size is set by the scenario; D-BL4EQ7G7ZG3F3M3I's promise to tighten the gates points to a backlog item for new bars once M1 adds its load
  - mise run check and dp check pass
---

# task/t-audit-fixes

## Purpose
The decision records say what is true today, as the owner's answers on the audit sheet drive-calls/2026-12-20b ask

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
Coder running.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- D-4RELTDOUQEOXWSWY: names battle_tour as the march path, says it only reports, and that crush_close also drives crush_1k (the laptop check); content/bench/benches.json render-gate now has `gates: []` and bench/runner/config.pmr#read_gates accepts none (a bench without gates reports and is never over); render-gate-tiered/follow/full keep their bars (B-WJT5OYMVPWV72KF4 calls follow an extra periodic gate); dry-run of mise run bench:gate loads the config
- Cornerstones, text only (importance and status untouched, no --force): D-4V36OLH2HLC3LFL4 names snapshots (D-HIF5COZLUTITDA4D) instead of an open netcode model; D-Y2CTB5SOQUWWXMAL says only battle save exists and cues B-AB6DHJDBJSFW25OC, B-SC6LYDIAIAVD5UTK, B-T6DO2KRXIZWN4KRW, ref core/save/battle.pmr; D-56PH74KVVMEHJP6V cites kickoff-2 answer cornerstones/coop-same-mode and tells battle bubbles from the campaign bubble
- Backlog: B-T6DO2KRXIZWN4KRW (absent player's party), B-SIMV2QWHUDVI2KM4 (a server scales a scenario's battle size, the owner's idea), B-2TCIV6THOJZVEHAM (new bench bars once M1 adds its load)

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
