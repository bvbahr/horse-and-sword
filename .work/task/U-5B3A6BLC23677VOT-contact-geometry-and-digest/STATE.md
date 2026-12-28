---
phase: execute
parent: U-TZCXE3DR6OJFWGIB
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - core/battle/forms.pmr and core/battle/contact.pmr build, test, and load deterministically on top of core/shapes/{bodies,poses,units} with zero duplicated shape parsers, BAKE_BYTES_MOST = 16 MiB pre-allocation guard, proven conservative bounds (L-SAG26UYNULBIZRSI), and exact geometry defining overlap (L-LNF2X3KW4YE4BRXH)
  - Shape documents (bodies.json, poses.json, units.json) are hashed into Content.digest when loaded, with no silent fallback on missing or invalid shipped content
  - Client-vs-sim agreement tests verify every shipped fighter's rules blocks lie within 5 mm of drawn blocks across all poses, swept contact matches drawn block intersection within 2.5% on sampled pairs, and weapon motion stays within 5 cm median; all 5 gates pass with existing battle verdicts unchanged
---

# task/contact-geometry-and-digest

## Purpose
Port deterministic baked contact geometry (`core/battle/forms.pmr`, `core/battle/contact.pmr`), `Content.digest` hashing of render shape documents, `BAKE_BYTES_MOST = 16 MiB` reload-arena protection, and client-vs-sim agreement tests cleanly onto the shared `core/shapes/*` readers without changing existing battle verdicts.

## Scope
In:
- `core/battle/forms.pmr`, `core/battle/contact.pmr`, and their unit tests built directly on `core/shapes/{bodies,poses,units}` (zero duplicated JSON shape parsers).
- Hashing `bodies.json`, `poses.json`, and `units.json` into `Content.digest` in `core/battle/content.pmr` with explicit render-dir handling and no silent fallback on missing or invalid shipped content.
- Client-vs-sim agreement tests in `client/pose_test.pmr` (within 5 mm blocks across all poses, within 2.5% swept contact on sampled pairs including bearers, within 5 cm median weapon motion).
Out: changing melee verdicts or switching strikes to contact (later step after `s-weapon-lengths` and `s-body-turns`), host threading, save format changes, balance tuning, and `core/shapes/*` extraction (sibling `U-X7B4QGSF2ZI4HKES`).

## Context & constraints
- Second vertical child of `U-TZCXE3DR6OJFWGIB` (`slice/s-contact-shapes`, M2 `PLAN.md` Step `5l`); waits for sibling `U-X7B4QGSF2ZI4HKES` (`task/shared-shape-readers`) to merge onto `main`.
- Reference implementation with `astra`-verified `contact.pmr`, `shafts_near` exact near-parallel prefilter, `BAKE_BYTES_MOST = 16 MiB`, and independent agreement oracle is preserved on branch `s-contact-shapes` (`e9efbed` in `gpc21:/scratch/agent1/horse-and-sword/s-contact-shapes`).
- Follow `L-LNF2X3KW4YE4BRXH` and `L-SAG26UYNULBIZRSI`.

## Next
Sibling `U-X7B4QGSF2ZI4HKES` (`task/shared-shape-readers`) landed on `main` (`db03c237`). Branch off `main` and dispatch Slot 2 coder to port `core/battle/{forms,contact}.pmr`, `Content.digest` shape hashing, and client-vs-sim agreement tests cleanly onto `core/shapes/*`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
