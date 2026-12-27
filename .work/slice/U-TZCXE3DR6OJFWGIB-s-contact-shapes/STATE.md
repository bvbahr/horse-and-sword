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
Launch Slot 2 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/s-contact-shapes` to port `forms.pmr`, `contact.pmr`, content digest hashing, and unit + client-vs-sim agreement tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
