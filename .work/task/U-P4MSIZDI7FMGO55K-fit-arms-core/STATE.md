---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Pure Pomar library modules under dev/fit_arms/ (math3, fk, lm, spec, fitter) built directly on core/shapes/{bodies,poses}, core/battle/melee, and std/* (zero client/ or Python/SciPy dependencies) implement exact FK matching core/shapes/poses and client/pose, a deterministic LM nonlinear least-squares solver with honest evaluation accounting and nonfinite Jacobian handling, strict turn-spec parsing/validation (absolute 17 deg hip yaw cap, core/shapes/poses schema bounds, and branching-carrier two-handed parry detection via poses::carries_branch), and full-trajectory/guard arm fitting across sword, spear, bare_sword, and lance rigs using true distal metal-point weapon tips
  - Automated unit tests under dev/fit_arms/ (fk_test, lm_test, fitter_test) prove exact distal weapon tip coordinates across all four rig families, zero-turn identity (<= 0.1 mm position and <= 0.1 deg orientation drift with unchanged arm angles), full-turn convergence across sword, spear, bare_sword, and lance rigs, one-handed zero-yaw parry guard-turn acceptance vs two-handed branching-carrier rejection, and every individual debug test finishes well under 10 s
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check (including pomar test dev) all pass with zero changes to shipped content JSON or battle verdicts
---

# task/fit-arms-core

## Purpose
Build the pure Pomar offline arm-fitting numerical library under `dev/fit_arms/` (`math3`, `fk`, `lm`, `spec`, `fitter` + unit tests; Step 2a of `slice/s-body-turns` `DESIGN.md`, M2 `PLAN.md` Step `5k`) directly on `core/shapes/{bodies,poses}`, with zero `client/` or Python/SciPy dependencies, cleanly separated from the JSON emitter, drift checker, and CLI (`U-4BYBVNHTV26K64QS`).

## Scope
In:
- `dev/fit_arms/{math3,fk,lm,spec,fitter}.pmr` and unit tests (`fk_test.pmr`, `lm_test.pmr`, `fitter_test.pmr`):
  - Exact FK matching `core/shapes/poses.pmr` and `client/pose.pmr`, scanning all weapon blocks for true distal weapon tips (including +275 mm spearhead and +340 mm lance point), chest/shield clearance penalties (including sideways rider shield).
  - Pure Pomar LM solver with honest `max_evals` accounting across all residual & FD probes, backward/small-step fallback and honest failure on unrecoverable nonfinite Jacobian probes, sparse `[col_lo, col_hi)` normal equations, and lossless pose-locality residual caching.
  - Strict turn-spec parser & rig validator enforcing hard `17.0 deg` hip yaw limit, `core/shapes/poses.pmr` angle/shift bounds (`[-360, 360]` deg, `[-2, 2]` m, finiteness), unsupported blow-phase rejection, and true branching-carrier two-handed parry detection (`poses::carries_branch`, NOT `most.yaw == 0.0`).
  - Full-trajectory blow fitter and single-moment guard fitter with `polish_rounded_guard`, zero-turn identity (`0.00 mm`, `0.00 deg`), and fast debug-mode tests (`<= 3 s` each).
Out: JSON emission (`emit.pmr`), drift checker (`check.pmr`), CLI binary (`main.pmr`) — handled in sibling `U-4BYBVNHTV26K64QS` (`task/fit-arms-cli-and-checker`). Also out: editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Architectural split of `U-P4MSIZDI7FMGO55K` after `astra` Verification Pass 1 on monolithic `body-turns-arm-fitter` (`61f22dfc`, 6,700+ lines) resolved 9/10 findings and left only 2 Mediums (1 in `spec.pmr:751,797` zero-yaw two-handed heuristic; 1 in `emit.pmr` symlink-before-`..` output path canonicalization). Reference commits preserved on branch `body-turns-arm-fitter` (`61f22dfc`).
- Must stay acyclic (`dev/fit_arms/` imports only `core/shapes/*`, `core/battle/*`, `core/content/*`, `std/*`; never `client/`), pass cross-OS `pomar check --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, and `mise run check` (`pomar test dev`).

## Next
Branch `fit-arms-core` off `main`, port `math3`/`fk`/`lm`/`spec`/`fitter` + unit tests cleanly from reference `61f22dfc` with `is_two_handed_parry_rig` fixed to use `poses::carries_branch` (plus one-handed zero-yaw parry regression test), verify all gates, and send to independent `astra` review.

## Evidence
- Prior monolithic `body-turns-arm-fitter` (`b7ce0f94..61f22dfc`) passed `astra` Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.body-turns-arm-fitter-review.01MAYSJ0NCPSX1B74FHEQZX4YS.11.md`) on 9/10 findings (all 4 Highs + 5 Mediums + cache/sparse optimizations VERIFIED CLEAN), leaving only `spec.pmr:751,797` (`most.yaw == 0.0` two-handed heuristic) and `emit.pmr` (symlink+`..` path collision). Split cleanly into `U-P4MSIZDI7FMGO55K` (`task/fit-arms-core`) and `U-4BYBVNHTV26K64QS` (`task/fit-arms-cli-and-checker`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
