---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-27
success_criteria:
  - core/battle/forms.pmr and core/battle/contact.pmr build, test, and load deterministically from render content, with proven conservative bounds (L-SAG26UYNULBIZRSI) and exact geometry defining overlap (L-LNF2X3KW4YE4BRXH)
  - Shape documents (poses, bodies, units) are hashed into Content.digest when loaded, with no silent fallback on missing or invalid shipped content
  - Client-vs-sim agreement tests verify every shipped fighter's rules blocks lie within 5 mm of drawn blocks across all poses, swept contact matches drawn block intersection within 2.5% on sampled pairs, and weapon motion stays within 5 cm median
  - 'Existing battle verdicts are unchanged: mise run check, check:traps, net:hash (1 and 4 threads), save:resume, and smoke all pass'
---

# slice/s-contact-shapes

## Purpose
Move weapon, shield, body, and horse contact shapes and proven exact contact geometry into core battle rules and include shape content in the battle content digest, without yet changing battle verdicts (step 1 of D-ENMXGY6ZVKDLQPSP, needed by weapon lengths' reach check).

## Scope
In: `core/battle/forms.pmr`, `core/battle/contact.pmr`, hashing render shape documents (`poses.json`, `bodies.json`, `units.json`) into `Content.digest` in `core/battle/content.pmr`, unit tests for `forms` and `contact`, and client-vs-sim agreement tests in `client/pose_test.pmr`.
Out: changing melee verdicts or switching strikes to contact (later step after `s-weapon-lengths` and `s-body-turns`), host threading changes, save format changes, balance tuning, and cramped attack-selection AI.

## Context & constraints
- Reference implementation with proven exact bounds (crush 1t p99 = 6.78 ms) lives on throwaway branch `contact-hits-cost` (`8846739`) — port cleanly onto current `main` (do not blindly merge the branch, since it also carries throwaway strike-deciding hooks, save edits, and older sideways-slashes commits).
- Follow `L-LNF2X3KW4YE4BRXH` (exact geometry defines overlap/containment; never depend on an inexact prefilter) and `L-SAG26UYNULBIZRSI` (all spatial bounds must be proven conservative against the exact test).
- Watch test fixtures that pass a temporary battle content directory without a `../render` sibling (e.g., `dev/battle/reload_test.pmr`, `core/net/testdata/`, `core/net/room_test.pmr`, `core/save/host_test.pmr`, `bench/trials/plan.pmr`): handle render-dir loading explicitly with zero silent fallbacks on missing or invalid shipped content.
- Existing battle verdicts and `net:hash` must remain unchanged on `main`.

## Next
Stopped after Verification Pass 1 under `dev-drive` "Reviews end" for architectural re-scope. Branch `s-contact-shapes` (`e9efbed` in `gpc21:/scratch/agent1/horse-and-sword/s-contact-shapes`) is preserved cleanly with verified `contact.pmr`, baking, digest hashing, and agreement tests; both remaining Medium findings (`forms.pmr:1656-1659,1690-1705` missing weapon/shield-to-rig check vs `client/units.pmr:78-83`; `forms.pmr:892-899` required `guards_with` vs `client/poses.pmr:269-279`) stem from duplicating ~500 lines of `bodies.json`/`poses.json`/`units.json` parsing in `core/battle/forms.pmr`. Because `task/sideways-slashes` (awaiting owner on `drive-calls/2026-12-27-shaft-left`) also updates `client/poses.pmr` and `poses.json` (`through`, per-guard `limb`, matching M2 `PLAN.md` dependency `5e -> 5l`), wait for `sideways-slashes` to land on `main`, then split out a shared pure shape-schema reader used by both `client/{bodies,poses,units}.pmr` and `core/battle/forms.pmr` and land the preserved `contact.pmr` + baking + tests on top.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Initial implementation on `s-contact-shapes` (`6386cab`, `5c8cb5a`, `7c37830`) reviewed by `astra` (`horse-and-sword.contact-shapes-review`): REQUEST CHANGES with 6 findings (3 High: near-parallel shaft prefilter counterexample, multi-rig mount / duplicate rig ownership, missing `Reader.finish()` & `through` mismatch; 3 Medium: silent missing/excess weapon shafts, unbounded bake table vs 32 MiB reload arena, agreement oracle deriving labels from `table.blocks` & skipping bearers).
- Fix Round 1 (`e9efbed`) resolved 5 of 6 findings (`shafts_near` exact near-parallel prefilter + 8 m counterexample & 120 tilted trials; rig ownership & multi-rig mount validation; `Reader.finish()`; fail-closed weapon shafts & club/crossguard geometry; `BAKE_BYTES_MOST = 16 MiB` pre-allocation cap; independent client oracle verifying 21 forms / 583 blocks 1-to-1, worst corner `0.00394 mm`, 11 distinct strikers including 3 bearers `150/6300 = 2.381%`, motion medians `<= 2.812 cm`). Lead directly ran 45/45 targeted tests (`forms_test`, `content_test`, `contact_test`, `reload_test`, `pose_test`) and coder reported all 5 gates passing (`check`, `check:traps`, `net:hash` 1t/4t `0x9794cfeb499a165c`, `save:resume` 300/300, `smoke`).
- Verification Pass 1 (`astra`, `gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.contact-shapes-review.01MAWSK0W164DAQTAZD47CNQ3P.9.md`): confirmed Findings 1, 2, 4, 5, and 6 resolved; REQUEST CHANGES on 2 remaining Medium schema-parity findings (`forms.pmr:1656-1659,1690-1705` vs `client/units.pmr:78-83`, and `forms.pmr:892-899` vs `client/poses.pmr:269-279`). Stopped for re-scope rather than running a second fix round on unchanged duplicated-parser scope.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: Pomar UFCS resolves `x.foo()` to an imported free function when present, silently shadowing struct methods or diverging on parameter mutability if names collide
- [ ] learning: `Content.load` runs inside the 32 MiB reload arena during live reload, so baked contact tables need an explicit pre-allocation byte budget (`BAKE_BYTES_MOST`) enforced before allocating arrays
- [ ] learning: Duplicating strict JSON schema parsers between `client` and `core` causes repeated parity drift on optional fields and cross-document checks; share pure schema readers in `core` and layer client-only checks on top
