---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr activates low-latency victim Hit/Blocked from fight::Verdict and 2-phase PendingStruck (selecting reaction winners before flash-eclipse pruning with last-write-wins equal-rank Struck coalescing) and correlates them bidirectionally against snapshot state.react using a sound judgement-window bound so handover crossing jumps, 3-identical-impact mod-3 generation wraps, interleaved multi-impact arrivals, overwritten early impacts, missing echoes, and pre-landing snapshots emit exact sequence counts with zero double-fires and zero swallowed hits
  - client/served_test.pmr proves every criterion above including the handover post-fence jump + delayed judgement regression, the 3-identical-impact mod-3 gen wrap from non-zero generation regression, interleaved H1/N1 multi-impact regressions, and end-to-end loopback served::take() proofs; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-early-victim-dedup

## Purpose
Layer low-latency victim `Hit`/`Blocked` reaction activation (`fight::Verdict` and 2-phase `PendingStruck`) and a sound judgement-window bidirectional correlation table onto `client/served.pmr` on top of `U-3PC7TV7FEJ2TCYK6`.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: `core/` and `content/` (no wire or sim changes); authoritative snapshot `state.react` edge feed and attacker `Checked` (land first in `U-3PC7TV7FEJ2TCYK6`); Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Split from `U-3PC7TV7FEJ2TCYK6` under `Reviews end` after `astra` Verification Pass 1 (`10859e91`) identified two remaining High defects in `early_reacts` correlation:
  1. Handover crossing (`handover_fenced`) retired `early_reacts` with `land <= told_at`, discarding a post-handover delayed-judgement token (`land > handover_floor`, judged at `J > told_at`) when playback jumps directly past `land`.
  2. Three identical impacts wrapping 2-bit `gen` (`1 -> 2 -> 3 -> 1`) across dropped snapshots leave `state_react == last_react`, bypassing generation-step matching and leaving stale tokens alive to swallow a genuine 4th impact.
- Depends on `U-3PC7TV7FEJ2TCYK6` (`task/reaction-served-snapshot-and-checked`) landing on `main` first; reference branch `reaction-served-feeds` (`10859e91`) preserved read-only until this task lands.
- Must prove a mathematically sound judgement upper bound (checking `core/net/fight.pmr` `Down.tick` retransmission semantics and `rewind_most` judgement window) before implementing retirement rules.


## Next
Wait for `U-3PC7TV7FEJ2TCYK6` (`task/reaction-served-snapshot-and-checked`) to land on `main`, verify exact `core/net/fight.pmr` judgement-tick bounds, then implement and prove the sound correlation table in a fresh worktree.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
