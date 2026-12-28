---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Pure-Pomar dev/fit_arms/emit.pmr emits valid poses.json and bodies.json (with detached like-rigs matching core weapon_guards parry inheritance, symmetric waist_y torso/hips reclassification, zero-turn precision preservation, and in-memory core-reader pre-write validation via bodies::Bodies.read and poses::Poses.read) with zero OS filesystem commit or C-helper dependencies
  - Pure-Pomar dev/fit_arms/check.pmr verifies full FK trajectory position & full-trajectory flat-angle drift, guard/parry/strike_least and global pose/parry scalar parity, default guards_with/strikes_with parity, non-chain limb parent/joint/added-limb invariants, full melee timing and tick_hz parity, multi-body landmarks/tags, and conflicting filter rejection
  - Automated pure-Pomar tests in dev/fit_arms/emit_check_test.pmr prove zero-turn identity, full-turn convergence across all 4 rig families, legal like-rig parry omission + core-reader pre-write validation, and every checker tamper (including non-chain reparenting, melee/tick_hz, default guards_with/parry_ms, and follow-only blade roll) with every individual debug test finishing <= 3s
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check all pass with zero changes outside dev/fit_arms/
---

# task/fit-arms-emit-and-check

## Purpose
Layer the pure-Pomar JSON emitter, in-memory core-reader validator, and drift checker cleanly on top of `task/fit-arms-foundation` (`U-P4MSIZDI7FMGO55K`) and `task/fit-arms-solver` (`U-WS2XRFHPKQ5AKWWZ`), isolating domain serialization and drift verification from cross-platform atomic filesystem I/O and the CLI entry point (`U-C3BQ5M7AICXEEFR6`).

## Scope
In:
- `dev/fit_arms/emit.pmr` (pure in-memory emitters and validators only): `emit_poses_json` (detached non-turning `"like"` rigs matching `core/shapes/poses.pmr:298-317` `weapon_guards` parry inheritance, plus exact unrounded precision preservation for untouched zero-turn rows), `emit_bodies_json` (symmetric `waist_y` torso/hips/skirt/cape tagging), `validate_prepared_pair`, and `PreparedOutputs.prepare_fit_outputs` (validating the emitted `(poses_json, bodies_json)` pair in memory via `reader::Reader.open`, `bodies::Bodies.read`, and `poses::Poses.read`).
- `dev/fit_arms/check.pmr`: full FK trajectory position and full-trajectory (raise/strike/follow/recover) flat-angle drift, guard/parry/`strike_least`, global `poses::Poses` parameters, default `guards_with`/`strikes_with` limb names, non-chain limb parent (enforcing `fitter.pmr:1377-1385` root/`hips`/`trunk` -> `trunk` when tagged, strict equality otherwise), joint position (`<= 0.1 mm`), and unexpected added-limb rejection, complete `melee.json` timing + `tick_hz` parity, multi-body landmarks/tags, and conflicting `--spec`/`--rig` filter rejection.
- `dev/fit_arms/emit_check_test.pmr`: fast debug-mode domain tests (`<= 3 s` each) covering zero-turn precision, all 4 rig families, `like`-rig parry inheritance + pre-write validation, and the full tamper matrix.
Out: OS-split filesystem helpers (`fs*.{pmr,c}`), path canonicalization, atomic multi-file commit/rollback (`io.pmr`), and the `fit-arms` CLI (`main.pmr`) — moved to sibling `U-C3BQ5M7AICXEEFR6` (`task/fit-arms-cli-and-atomic-io`). Editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Split cleanly from `fit-arms-cli-and-checker` (`d09785d5`) after `astra` Verification Pass 1 confirmed all pure emitter/validator/checker logic (`emit.pmr` lines 1197–1940 and `check.pmr`) had 0 open findings while 4 findings remained exclusively in the OS filesystem commit/aliasing layer.
- Zero files touched outside `dev/fit_arms/`.

## Next
Branch `fit-arms-emit-and-check` off `main`, port pure `emit.pmr` (lines 1197–1940 of `d09785d5` plus `EmitError`/`PreparedOutputs`), `check.pmr`, and pure domain tests from `d09785d5` (dropping all OS filesystem/commit/CLI code), verify all gates, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
