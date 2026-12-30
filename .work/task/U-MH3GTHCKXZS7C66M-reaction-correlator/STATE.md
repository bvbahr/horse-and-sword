---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/react_corr.pmr implements the pure, zero-I/O snapshot-interval correlation and visible-track state machine on top of client/react_tables.pmr (SnapReact fixed ring with refutable reverse and forward-covered bindings, fence_snap_hist handover invalidation, visible ReactTrack react_tick provenance preserving post-boundary forward reactions across implicit/explicit stale gaps and handover fences while clearing pre-boundary reactions, and O(1) dead-victim cleanup)
  - client/react_corr_test.pmr proves all 24x5 mixed-fate and identical-byte mod-3 wrap interleavings plus AI-only variants, same-tick Blocked+Hit suppression, handover pre-fence invalidation, live-window retransmit idempotence, stale-gap clearing of stale reactions AND preservation of post-gap forward reactions (T100 latch -> J201 forward Hit -> stale-gap Snap200 -> Snap201 with same-frame Checked rejection), and O(1) dead-victim stability; zero edits to core/, content/, or client/served.pmr; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-correlator

## Purpose
Implement and exhaustively verify the pure, zero-I/O snapshot-interval correlation and visible-track state machine (`client/react_corr.pmr` + `client/react_corr_test.pmr`) on top of `client/react_tables.pmr`, with refutable `SnapReact` bindings, handover fencing, and visible-reaction `react_tick` provenance across stale-gap and handover resets.

## Scope
In: `client/react_corr.pmr` and `client/react_corr_test.pmr` only (importing `./react_tables`).
Out: `core/`, `content/`, `client/react_tables.pmr` (landed first in prerequisite `U-2KQYPHRPMFYVIP6X` `task/reaction-corr-tables`), `client/served.pmr`, and `client/served_test.pmr` (wiring lives in sibling `U-6RB2WN5N4HL76TDF` `task/reaction-served-early-wiring`).

## Context & constraints
- Second half of the architectural split separating table mechanics (`U-2KQYPHRPMFYVIP6X`, `client/react_tables.pmr`) from the snapshot-interval correlation and visible-track state machine (`client/react_corr.pmr`).
- Read-only reference branch `reaction-correlator` (`2df73c26`) holds the prior verified correlation state machine (`astra` VP1 verified H1 forward-covered refutation, H2 handover binding invalidation, M1 live-window retransmit idempotence, and L1 24×5 interleaving matrix all RESOLVED); delete `reaction-correlator` once this task lands.
- Must track `react_tick` (the originating tick of visible `track.react`, `0` for attacker `Checked` or cleared state) and clear visible reaction/rank on stale-gap / handover resets ONLY when `react_tick <= boundary` so genuinely post-gap forward reactions (`react_tick > told_at`, e.g. T100 latch → J201 forward Hit on frame 6 → stale-gap Snap200 on frame 6 → Snap201) preserve visibility and same-frame rank while stale pre-boundary reactions (`react_tick <= told_at`) clear as before.

## Next
Queued behind `U-2KQYPHRPMFYVIP6X` (`task/reaction-corr-tables`). Once `U-2KQYPHRPMFYVIP6X` lands on `origin/main`, create worktree `/scratch/agent1/horse-and-sword/reaction-correlator-sm` off `origin/main`, implement `client/react_corr.pmr` + `client/react_corr_test.pmr` on `client/react_tables.pmr` with `react_tick` visible provenance, pass independent `astra` review, land via `mise run land`, and delete reference branch `reaction-correlator` (`2df73c26`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
