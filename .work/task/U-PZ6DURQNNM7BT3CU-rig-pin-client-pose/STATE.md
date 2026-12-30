---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/pose.pmr invokes poses::solve_pin after idle transforms for rigs with pin across active combat, full idle, partial fight-to-idle transitions, gait, Shield-tagged blocks, and rearing (with precomputed pin_parent_idle, grip-relative f64 3x3 inverse_compose_moved guarded against f32 overflow plus exact fast local path at idled <= 0.0, pinned gait/idle suppression across all placement loops, sound reach_of culling, and <= 0.1 mm same-origin agreement with core/battle/forms.pmr)
  - client/pose_test.pmr proves same-origin client-vs-forms agreement (<= 0.1 mm), glide continuity across active/partial/full idle, Shield-tagged and untagged full/partial idle, active gait + 20-deg swing suppression across all modes, simultaneous rearing + idle, wide-field 50 m / 100 km parity, and death continuity; zero core/, dev/, or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume 4/4 all pass
---

# task/rig-pin-client-pose

## Purpose
Wire `poses::solve_pin` into `client/pose.pmr` across combat, full idle, partial fight-to-idle transitions, gait, `Shield`-tagged blocks, and rearing once `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) lands on `main`, unblocking `U-FBXKSOR4MSQDLKQC` (`task/mounted-bearer-sword`) Fix Round 1.

## Scope
In: `client/pose.pmr` and `client/pose_test.pmr` only.
Out: `core/`, `dev/`, `content/`, and `client/{battle_view,served,observer}.pmr`.

## Context & constraints
- Split cleanly from `U-PG3WL4UI22ZU2L7N` under `Reviews end` after `astra` Verification Pass 1 (`5431ed60`, preserved read-only on branch `rig-limb-pin`) confirmed all `client/pose.pmr` and `client/pose_test.pmr` changes (H1 post-idle `solve_pin`, `pin_parent_idle`, grip-relative `f64` 3×3 `inverse_compose_moved` with `fits_f32` guard, fast local path at `idled <= 0.0`, pinned gait/idle suppression, `reach_of` bounds, wide-field parity, idle/partial/gait/rearing proofs) RESOLVED with `0H/0M/0L`.
- Waits strictly for `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) to land on `origin/main`, then lands cleanly in one round and deletes reference branch `rig-limb-pin` (`5431ed60`).


## Next
Prerequisite `U-PG3WL4UI22ZU2L7N` landed on `origin/main` (`86251ace`). Create worktree `/scratch/agent1/horse-and-sword/rig-pin-client-pose` off `origin/main`, bind `U-PZ6DURQNNM7BT3CU`, port and verify `client/{pose,pose_test}.pmr` from `rig-limb-pin` (`5431ed60`), pass independent `astra` review, land via `mise run land`, delete reference branch `rig-limb-pin` (`5431ed60`), and unblock `U-FBXKSOR4MSQDLKQC` Fix Round 1.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
