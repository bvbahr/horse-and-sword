---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr wires client/react_corr.pmr for low-latency victim Hit/Blocked activation from fight::Verdict and 2-phase PendingStruck (pre-eclipse winner selection with last-write-wins equal-rank Struck coalescing), shares ReactBuffers.make(allocator, tick_hz) across Served.join() and Served.for_test_with(), and clears per-victim correlation state only on alive-to-dead transitions (zero per-frame corpse scans)
  - client/served_test.pmr proves end-to-end loopback Served.join() UDP playback, handover post-fence jump + delayed judgement, 3-identical-impact and mixed-fate mod-3 wraps, lethal react_gen == 0 non-arming, and dead-agent O(1) stability; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-early-wiring

## Purpose
Wire the standalone `client/react_corr.pmr` reaction correlator into `client/served.pmr` (`fight::Verdict`, 2-phase `PendingStruck`, shared `ReactBuffers.make`, alive-to-dead transition cleanup, handover/stale fencing) and prove end-to-end loopback UDP `Served.join()` playback in `client/served_test.pmr`.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: `core/`, `content/`, `client/react_tables.pmr`, `client/react_corr.pmr` (landed first in prerequisites `U-2KQYPHRPMFYVIP6X` `task/reaction-corr-tables` and `U-MH3GTHCKXZS7C66M` `task/reaction-correlator`), Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Final wiring step of Step 2b-iii under `U-6SKE3CVEM5GY7IKZ` (`slice/s-body-reactions`), queued immediately after `U-MH3GTHCKXZS7C66M` (`task/reaction-correlator`) lands on `main`.
- Read-only reference branch `reaction-served-early-victim-dedup-v2` (`4f65291f`) holds the prior monolithic wiring & loopback tests (`L-WVA6SLHCGAFXVGKN` 2-phase `PendingStruck`, pre-eclipse reaction winner selection, last-write-wins equal-rank `Struck` coalescing, shared `ReactBuffers.make(allocator, tick_hz)`, and `Served.join()` loopback harness); delete both read-only reference branches (`reaction-served-early-victim-dedup` `3115e58c` and `reaction-served-early-victim-dedup-v2` `4f65291f`) once this task lands.
- Must call `react_corr` death cleanup ONLY on alive-to-dead transitions (`was_standing and not now_standing`, never scanning dead corpses every frame).

## Next
Queued behind `U-MH3GTHCKXZS7C66M` (`task/reaction-correlator`). Once `U-MH3GTHCKXZS7C66M` lands on `origin/main`, create worktree `/scratch/agent1/horse-and-sword/reaction-served-early-wiring`, wire `client/react_corr.pmr` into `client/served.pmr` + `client/served_test.pmr`, pass independent `astra` review, land via `mise run land`, and delete both old reference branches.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
