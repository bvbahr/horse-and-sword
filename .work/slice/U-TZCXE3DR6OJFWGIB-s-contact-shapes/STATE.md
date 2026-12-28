---
phase: finalize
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
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Initial implementation on `s-contact-shapes` (`6386cab`, `5c8cb5a`, `7c37830`) reviewed by `astra` (`horse-and-sword.contact-shapes-review`): REQUEST CHANGES with 6 findings (3 High: near-parallel shaft prefilter counterexample, multi-rig mount / duplicate rig ownership, missing `Reader.finish()` & `through` mismatch; 3 Medium: silent missing/excess weapon shafts, unbounded bake table vs 32 MiB reload arena, agreement oracle deriving labels from `table.blocks` & skipping bearers).
- Fix Round 1 (`e9efbed`) resolved 5 of 6 findings (`shafts_near` exact near-parallel prefilter + 8 m counterexample & 120 tilted trials; rig ownership & multi-rig mount validation; `Reader.finish()`; fail-closed weapon shafts & club/crossguard geometry; `BAKE_BYTES_MOST = 16 MiB` pre-allocation cap; independent client oracle verifying 21 forms / 583 blocks 1-to-1, worst corner `0.00394 mm`, 11 distinct strikers including 3 bearers `150/6300 = 2.381%`, motion medians `<= 2.812 cm`).
- Verification Pass 1 (`astra`, `gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.contact-shapes-review.01MAWSK0W164DAQTAZD47CNQ3P.9.md`): confirmed Findings 1, 2, 4, 5, and 6 resolved; REQUEST CHANGES on 2 remaining Medium schema-parity findings (`forms.pmr` vs `client/units.pmr` and `client/poses.pmr`). Re-scoped architecturally into two vertical children so `core` and `client` share one set of pure shape readers.
- Child 1 (`U-X7B4QGSF2ZI4HKES`, `task/shared-shape-readers`): extracted pure `core/shapes/{bodies,poses,units}.pmr` + thin `client/` validation layer + 27 caller updates; passed `astra` Round 1 (`VERDICT: APPROVE`, 0 High, 0 Medium), merged `--no-ff` onto `main` at `db03c237`, passed all 7 post-merge gates, harvested `L-DNKQECVPZJ576IG5` and `B-G6Y2D324XHD3KM2Y`, closed at `a8928578`.
- Child 2 (`U-5B3A6BLC23677VOT`, `task/contact-geometry-and-digest`): built deterministic `core/battle/forms.pmr` and `core/battle/contact.pmr` directly on `core/shapes/*` (zero duplicated parsers, zero C `libm` trig, `BAKE_BYTES_MOST = 16 MiB`, multi-weapon `SlotForms`, `Content.digest` shape hashing + `dev/battle/reload.pmr` restart-only watch, and client-vs-sim agreement tests: 583 shipped + 164 multi-weapon blocks within `0.004978 mm <= 5 mm`, swept contact `1.698%` / `2.153% <= 2.5%`, max motion median `2.812 cm <= 5 cm`); passed `astra` Verification Pass 1 (`VERDICT: APPROVE`, 0 High, 0 Medium, 0 Low), merged `--no-ff` onto `main` at `a8e96654`, passed all 7 post-merge gates (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/postmerge-contact-geometry.log`: cross-OS `pomar check . --os linux/macos/windows --deny-warnings`, `check-line-starts.sh`, `reuse lint`, `mise run check` 682/682, `check:traps` 393/393, `net:hash` 1t/4t identical `0x556aa9448a79741c`, `save:resume` 4/4 byte-identical, `smoke` pass), harvested `L-UIQMKCKPG6YEG36L` and `L-U6462776PRGHAQIT`, closed at `87898efd`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: Pomar UFCS resolves `x.foo()` to an imported free function when present, silently shadowing struct methods or diverging on parameter mutability if names collide
- [x] learning: `Content.load` runs inside the 32 MiB reload arena during live reload, so baked contact tables need an explicit pre-allocation byte budget (`BAKE_BYTES_MOST`) enforced before allocating arrays
- [x] learning: Duplicating strict JSON schema parsers between `client` and `core` causes repeated parity drift on optional fields and cross-document checks; share pure schema readers in `core` and layer client-only checks on top
