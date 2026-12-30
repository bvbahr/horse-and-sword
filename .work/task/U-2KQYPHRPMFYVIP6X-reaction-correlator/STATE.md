---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/react_corr.pmr implements a pure, zero-I/O, preallocated victim reaction correlation state machine (per-victim ReactTrack + ReactCorrelator with bounded early_reacts, SnapReact, pending_blocked, and live-window settled_hits) supporting forward early-victim retirement at J <= told_at, exact snapshot coverage via early_matches_state(retired.max_j, state_react), order-independent reverse-path matching including mixed-fate mod-3 generation wraps (holding ambiguous pre-bind Blocked notices against an unbound Hit snapshot and releasing distinct-tick Blocked notices on bind or any strictly later tick in the snapshot interval), lethal react_gen == 0 non-arming, handover/silent-floor fencing, and O(1) dead-victim cleanup (zero global scan when a victim has no active correlation entries)
  - client/react_corr_test.pmr proves every criterion above including all 24 arrival permutations (and snapshot-first vs notice-first interleavings) of astra's mixed-fate mod-3 wrap counterexample (T100 prev g1, J101 Blocked g2, J102 Hit g3, J103 Hit g1, J104 Hit g2), same-tick Blocked+Hit suppression in both orders, 3-identical-impact mod-3 wraps, missing-echo/interleaved-AI-impact exact coverage, >4 live-window settled_hits without contiguous eviction floors, handover post-fence jumps, and O(1) repeated-death stability; zero edits to core/, content/, or client/served.pmr; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-correlator

## Purpose
Extract and exhaustively verify a pure, zero-I/O, bounded-memory reaction correlation state machine (`client/react_corr.pmr` + `client/react_corr_test.pmr`) that correlates low-latency `(judge_tick, react_gen)` victim notices bidirectionally against authoritative 6-bit snapshot `state.react` emissions without arrival-order dependence or dead-agent per-frame scans.

## Scope
In: `client/react_corr.pmr` and `client/react_corr_test.pmr` (plus `client/pomar.toml` / module list only if required by Pomar's package layout).
Out: `core/`, `content/`, `client/served.pmr`, and `client/served_test.pmr` (thin UDP/Verdict/PendingStruck/loopback wiring lives in sibling `U-6RB2WN5N4HL76TDF` `task/reaction-served-early-wiring`).

## Context & constraints
- Architectural split following `astra` Verification Pass 1 (`1H/1M/0L`) on monolithic `reaction-served-early-victim-dedup-v2` (`4f65291f`, preserved read-only on branch `reaction-served-early-victim-dedup-v2` as reference until `U-6RB2WN5N4HL76TDF` lands; `3115e58c` also preserved read-only on `reaction-served-early-victim-dedup`).
- `astra` verified `H2` (exact `early_matches_state(retired.max_j, state_react)` coverage), `M1` (no contiguous eviction floor), `M2` (live-window `settled_hits`), and `L1` (`ReactBuffers.make`) all resolved, leaving two concrete issues that cleanly motivate extracting a standalone correlator module:
  1. **Mixed-fate mod-3 wrap order dependence (H1):** When snapshot `T104` (`prev_at=100, at=104`, `Hit, gen=2`) arrives unbound before `J101 (Blocked, gen=2)`, `J102 (Hit, gen=3)`, `J103 (Hit, gen=1)`, `J104 (Hit, gen=2)`, immediately suppressing `J101` on `react_gen == snap_gen` swallows `J101` in `J101`-before-`J104` order while emitting it in `J104`-before-`J101` order. Holding ambiguous pre-bind `Blocked` notices tied to the unbound `Hit` snapshot and releasing every held `Blocked` with `judge_tick != bound_tick` on bind — or `judge_tick < seen_tick` when any strictly later tick in `(prev_at, at]` arrives — makes all arrival permutations emit exact sequence counts while still suppressing same-tick `Blocked + Hit` (which shares `gen` and `tick` under `core/battle/sim.pmr#record_react`).
  2. **O(1) dead-victim cleanup (M):** Calling cleanup on an already-dead corpse every frame must never scan global tables; per-victim active-entry tracking (`has_active` / counts) ensures repeated death/clear calls for inactive victims are strictly O(1) no-ops.
- Preallocated bounded tables only (zero per-notice or per-frame heap allocation on hot correlation paths).

## Next
Create fresh worktree `/scratch/agent1/horse-and-sword/reaction-correlator` off `origin/main` (branch `reaction-correlator`), implement `client/react_corr.pmr` + exhaustive `client/react_corr_test.pmr`, pass independent `astra` review, and land via `mise run land` before running `U-6RB2WN5N4HL76TDF`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
