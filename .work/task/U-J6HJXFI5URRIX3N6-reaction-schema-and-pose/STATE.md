---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - Standalone content/render/reactions.json and client/reactions.pmr load and strictly validate moddable reaction parameters against melee.aims with zero changes to poses.json, bodies.json, core/battle/forms.pmr, or dev/fit_arms
  - client/pose.pmr applies a Tier-0 post-layer kinematic reaction system (fixed 16-byte Track.react, 1-branch inactive fast path, outlined cold math, anchor-local transforms, Rig.pin solved after waist reaction, all humanoid bodies including head limb=-1, bearer_* banner damping, both_hands, mounted trunk_yaw leans, Idle.off fallback, and stand_again frozen-reaction death continuity) and wires reactions.json load in client/main.pmr and client/main_test.pmr
  - client/reactions_test.pmr and client/pose_test.pmr prove strict schema rejection, exhaustive reach_of 8-corner culling soundness across all kinds x reactions x aims x phases x fight/idle/blend x trunk_yaw, directional Hit/Blocked/Checked visual grammar (including strike_least==none blows), shield/banner attachment and stationary lower body, 1P clear_m+bob_m (0.0733m) near-plane clearance across all 4 guard aims, death continuity zero-snap, and 100 km anchor-local parity
  - mise run check, cross-OS pomar check --deny-warnings --time, pomar fmt --check, check-line-starts, reuse lint --lines, dp check, and 5,000-agent bench:render (pose p99 delta <= +0.15 ms, frame p99 <= 16.67 ms) all pass
---

# task/reaction-schema-and-pose

## Purpose
Deliver Step 3 of `slice/s-body-reactions` (`U-6SKE3CVEM5GY7IKZ`): add the standalone moddable `content/render/reactions.json` schema and `client/reactions.pmr` loader/evaluator, integrate the Tier-0 post-layer kinematic reaction system into `client/pose.pmr` across all humanoid bodies (including mounted `Rig.pin` IK, `trunk_yaw`, `bearer_*` banner damping, and `stand_again` death continuity), wire `reactions.json` loading in `client/main.pmr` and `client/main_test.pmr`, and prove culling soundness, visual directional grammar, 1P near-plane clearance, death continuity, 100 km anchor-local parity, and 5,000-agent `bench:render` budget compliance.

## Scope
In:
- `content/render/reactions.json` (new standalone render content document)
- `client/reactions.pmr` & `client/reactions_test.pmr`
- `client/pose.pmr` & `client/pose_test.pmr`
- `client/main.pmr` & `client/main_test.pmr` (and any other client binary/render harness entrypoints that construct `pose::Rig` with loaded melee aims)
Out:
- `core/` (zero simulation/net/save changes)
- `content/render/poses.json`, `content/render/bodies.json`, `content/render/idle.json`, `content/render/results.json`, `content/render/crosshair.json`
- `dev/fit_arms/`
- Step 4 (`first_person_kick` camera impulse in `client/follow.pmr` and owner comparison filming) and Step 5 (retiring `results.pmr` / crosshair hit-blocked flashes).

## Context & constraints
- Builds on Steps 1, 2a, 2b-i, 2b-ii, 2b-iii-a, 2b-iii-b, and 2b-iii-c (all landed on `main` through `66f74c00`); `battle_view::AgentView.react: Reaction` (`ReactKind`, `aim`, `seq`) is already live across `observer.pmr` and `served.pmr`.
- Must follow `L-2HJFWTKKJ7S5XTJE` (anchor-local transforms through idle, blending, and IK for 0.0 deg 100 km parity), `L-Q6YLI5KWYQJF77DR` (outlined cold reaction builders so `pose_standing` stack & plain-part hot loop stay compact), `L-5REH3S6WUC66HPSC` (1-branch fast-path bypass when inactive), `D-T35VGH4NM46SFMPL` (exact `reach_of` upper bound covering `fought`, `idled`, `pin_idled`, `bearer_*` `waist_joint`, and `shift_most`), and `D-HOOPSH2WKQNBULBC` (shield/limb attachment).
- `Rig.pin` 2-bone IK (`poses::solve_pin`) must run AFTER `waist_spin` so pinned off-arms stay locked to their fixed grip even while the rider's torso flinches.
- Must work cleanly both with `idle::Idle.load(...)` and with `idle::Idle.off(...)` / `--idle-mode off` (fallback waist/neck joints when `body.idle_ref == None`).
- Reference design doc: `/scratch/agent1/horse-and-sword/scratch/s-body-reactions-plan/REPORT.md` (§2–§3, §5.2 Task 2).

## Next
Create worktree `/scratch/agent1/horse-and-sword/reaction-schema-and-pose` off `origin/main`, dispatch Slot 1 coder (`neon-xhigh`), run independent `astra` review, verify `bench:render` + all gates, and land via `mise run land`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
