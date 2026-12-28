---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - A pure Pomar offline tool under dev/ (built directly on core/shapes/bodies and core/shapes/poses with zero external Python/SciPy dependencies) fits wielding-arm and shield-arm pose angles to specified trunk/hip turns over full blow trajectories (wind_up, through, strike, follow) and static guards, and supports a drift-check mode that verifies whether fitted poses in poses.json still match their target trajectory/guard positions within tolerance
  - 'Zero-turn identity is proven by automated tests in dev/: with zero trunk/hip turns, fitting returns today''s shipped content (fist/tip/shield position and orientation error within 0.1 mm and arm angles unchanged), and fitting with non-zero turns converges accurately across sword-with-shield, spear, bare-sword, and rider rigs while keeping elbows/arms clear of the chest and behind the shield board'
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check (including pomar test dev) all pass with zero changes to shipped content JSON or battle verdicts
---

# task/body-turns-arm-fitter

## Purpose
Build the pure Pomar offline arm-fitting and drift-checking tool under `dev/` (Step 2 of `slice/s-body-turns` `DESIGN.md`, M2 `PLAN.md` Step `5k`) directly on `core/shapes/{bodies,poses}` with zero external Python/SciPy dependencies so subsequent content-fitting steps (sword+shield, spear, bare sword, riders) can fit arms to trunk/hip turns accurately and detect hand-edit drift.

## Scope
In:
- Pure Pomar offline tool and library under `dev/fit_arms/` (or `dev/poses/` — cleanly discovered by `pomar test dev` in `mise-tasks/check/static`) importing `core/shapes/bodies`, `core/shapes/poses`, and `core/battle/melee` directly:
  - Forward kinematics matching `client/pose.pmr` / `core/shapes/poses.pmr` exactly (limb parent chains, `Spin.of`, blow trajectory blend weights over `wind_up`/`through`/`strike`/`follow`, static guards).
  - Pure Pomar Levenberg-Marquardt nonlinear least-squares arm fitter (no external libraries) fitting wielding-arm (`arm`, `forearm`, `weapon`) and optional shield-arm (`off_arm`, `off_forearm`, `shield`) pose angles to specified trunk/hip turns while keeping elbows/upper arms clear of the torso and behind the shield board, supporting sword-with-shield, spear, bare-sword, and rider rigs.
  - Drift-check mode verifying whether fitted poses in a `poses.json` still match a reference unturned trajectory/guard within configurable position/orientation tolerances (so future hand edits cannot silently break a fit).
  - Comprehensive automated unit tests in `dev/` proving zero-turn identity (`<= 0.1 mm` error and unchanged arm angles on shipped rigs), non-zero-turn convergence across sword-with-shield, spear, bare-sword, and rider rigs, torso/shield clearance penalties, and drift-check pass/fail detection.
Out: Editing shipped `content/render/{bodies,poses}.json` (Steps 3–5 & 7 of `DESIGN.md`), filming owner clips, changing battle rules, or adding third-party/Python dependencies.

## Context & constraints
- Step 2 of `U-L5JVO24JSLOH7FUS` (`slice/s-body-turns`, M2 `PLAN.md` Step `5k`), unblocked by Step 1 (`task/body-turns-groundwork`, `a82c3bf8`) and `task/shared-shape-readers` (`db03c237`).
- Reference prototype math and design notes live in `gpc21:/scratch/agent1/horse-and-sword/scratch/body-turns/DESIGN.md` and `gpc21:/scratch/agent1/horse-and-sword/scratch/body-turns/tools/{fk,share}.py` (note: this host has no numpy/scipy, which is why the shipped tool is pure Pomar over `core/shapes/*`).
- Must stay acyclic (`dev/` imports `core/shapes/*`, never `client/`), pass cross-OS `pomar check --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, and `mise run check` (`pomar test dev`).

## Next
Branch off `main` into `/scratch/agent1/horse-and-sword/body-turns-arm-fitter` and dispatch Slot 1 coder to build the pure Pomar arm-fitting and drift-checking tool + tests under `dev/`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
