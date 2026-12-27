---
phase: execute
parent: U-RUBOIRVSAQVTOEIF
owner:
  - BR
  - agy
created: 2026-12-27
success_criteria:
  - DESIGN.md specifies general ballistic flight, hit geometry for both remaining contact branches (shared contact shapes or missile-only shapes; shields at rest included), tick placement and determinism, snapshot/wire state and bounded landed-missile display, player lag rule, multi-weapon carry, content schemas (long bow, steppe recurve bow, missiles, quivers), and archery/throwing skills integration
  - Throwaway volley+melee probe runs on deb19 on 1, 2, and 4 threads (serving included) on top of contact-hits-cost (8846739) and reports per-phase costs and headroom against the 8 ms sim gate and 3 Mbit/s wire budget, with pre-stated disproving bounds
  - Independent review by astra (agent-herder) passes with all findings resolved, and structural design decisions are recorded in .work/decisions/
---

# slice/s-ranged-design

## Purpose
Design general ballistic missiles and archers before any permanent code: flight physics, hit geometry (shared contact shapes or arrow-only shapes), tick placement, wire state, player lag rule, two-weapon carry, and archery/throwing skills integration, backed by a throwaway volley+melee probe on deb19

## Scope
In: architectural and data design (`DESIGN.md`) for general content-driven ballistics, multi-weapon carry, hit geometry (both remaining branches under `unless-contact=arrows-touch`: shared contact shapes if 26b-contact is yes, or missile-only contact shapes if no), tick placement and 1t==4t determinism, snapshot/wire state and bounded landed-missile display, player lag rule, content schemas (missile kinds, long bow, steppe recurve bow, quivers, `brains.json` ranged section), and `archery`/`throwing` skills integration; a throwaway volley+melee perf and wire probe on `deb19` (1, 2, 4 threads, serving included) built on `contact-hits-cost` (`8846739`); independent review by `astra`; structural decisions recorded in `.work/decisions/`.
Out: permanent simulation, net, save, or render code (waits for M2's sim slices to merge and 26b-contact to be answered); art/look and aiming-feel tuning; mounted archer implementation (design keeps the door open).

## Context & constraints
- Owner answers from drive-calls/2026-12-27a-archers/archers.answers.jsonl: bows first (suggested: long bow and steppe recurve bow), `unless-contact=arrows-touch` (shields at rest included even without melee contact hits), `player-bows=in-cut`, `quiver=limited` (content-driven), `friendly-fire=hits-anyone-careful`, `ordered-into-melee=order-overrides`, `mounted-archers=later`, and integrate `archery` (then `throwing`) skills.
- Performance baseline: `contact-hits-cost` (`8846739`) is 6.78 ms p99 on 1t, 3.80 ms on 2t, 2.48 ms on 4t on `deb19` against the 8 ms sim gate (D-BL4EQ7G7ZG3F3M3I); wire budget is 3 Mbit/s per player at 20 Hz snapshots (D-HIF5COZLUTITDA4D).
- Code is logic, content is moddable (PILLARS.md, D-IXVTAKKSGLMVXCRF); prose holds only why; every structural trade-off goes in `.work/decisions/`.
- The volley probe will be run again on M2's merged code before `s-arrows-fly` starts.


## Next
Survey current sim, contact-hits-cost, skills, brain, items, snapshot/wire, rewind, and save code; write `DESIGN.md`; run the throwaway volley+melee probe on `deb19`; review with `astra`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
