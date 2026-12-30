---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr activates low-latency victim Hit/Blocked from fight::Verdict and 2-phase PendingStruck (selecting reaction winners before flash-eclipse pruning with last-write-wins equal-rank Struck coalescing) and correlates them bidirectionally against snapshot state.react using exact host (judge_tick, react_gen) from U-POPJFRFRL3DPNOJ5 so handover crossing jumps, 3-identical-impact mod-3 generation wraps, rejected redraws, retransmitted multi-impact arrivals, interleaved AI/player impacts, lethal blows (react_gen == 0), missing echoes, and pre-landing snapshots emit exact sequence counts with zero double-fires and zero swallowed hits
  - client/served_test.pmr proves every criterion above including the handover post-fence jump + delayed judgement regression, the 3-identical-impact mod-3 gen wrap from non-zero generation regression, rejected-redraw / constrained-flexible arrival-order / retransmitted multi-impact regressions, lethal react_gen == 0 non-arming regression, and end-to-end loopback served::take() proofs; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-early-victim-dedup

## Purpose
Layer low-latency victim `Hit`/`Blocked` reaction activation (`fight::Verdict` and 2-phase `PendingStruck`) and exact point-tick `(judge_tick, react_gen)` bidirectional correlation onto `client/served.pmr` once `U-POPJFRFRL3DPNOJ5` (`task/fight-down-judge-tick`) lands.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: `core/` and `content/` (wire/save `judge_tick` + `react_gen` lives in prerequisite `U-POPJFRFRL3DPNOJ5`); authoritative snapshot `state.react` edge feed and attacker `Checked` (landed in `U-3PC7TV7FEJ2TCYK6`); Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Round 1 (`3115e58c`, preserved read-only on branch `reaction-served-early-victim-dedup` as test-scenario reference) attempted client-side `[judge_lo, judge_hi]` interval estimation without host judgement ticks. Independent `astra` review (`3H/0M/0L`) proved client-side interval estimation hits an information-theoretic indistinguishability on retransmitted straddling tokens over unchanged snapshots (H2), fails under host `hear()` rejected redraws (H1), and introduces arrival-order dependence in reverse `snap_hist` matching (H3).
- Prerequisite `U-POPJFRFRL3DPNOJ5` (`task/fight-down-judge-tick`) puts exact `(judge_tick, react_gen)` on `fight::Verdict`, `fight::Struck`, and `fighter::Ruled`, eliminating all three failure modes cleanly:
  - Lethal or non-latching blows carry `react_gen == 0` and never arm phantom forward tokens waiting for a nonexistent snapshot echo.
  - Living-victim blows carry exact `judge_tick = J` and `react_gen in 1..3`, forming the exact 6-bit `react_byte = (react_gen << 4) | (blocked << 3) | (aim & 7)`.
  - Zero straddling tokens: every forward token with `J <= told_at` retires unconditionally at `told_at`; every token with `J > told_at` survives untouched.
  - Zero arrival-order dependence: reverse `snap_hist` stores each emitting snapshot's `(prev_at, at, react_byte, bound_tick)` (never advancing a contiguous eviction floor over unconfirmed gaps) and matches late notices by exact `(gen, blocked, aim)` (plus same-tick `Hit > Blocked` dominance), while a preallocated live-window `settled_hits` table retains exact per-tick `Hit` dominance across the full accepted notice window.
  - Exact snapshot coverage over `(T_prev, told_at]`: when `retired.count == 0`, suppress iff `state_react == last_react`; when `retired.count > 0`, suppress iff `early_matches_state(retired.max_j, state_react)` (never replaying an already-emitted latest token when an earlier unseen AI impact was overwritten in the 1-byte snapshot field, while preserving unmatched earlier ticks for delayed wire notices and detecting any later or same-tick-upgraded unseen impact via mismatch against `max_j`).


## Next
Prerequisite `U-POPJFRFRL3DPNOJ5` landed on `origin/main` (`840b4171`). Create fresh worktree `/scratch/agent1/horse-and-sword/reaction-served-early-victim-dedup` off `origin/main` (branch `reaction-served-early-victim-dedup-v2`), implement point-tick `(judge_tick, react_gen)` victim activation & correlation in `client/{served,served_test}.pmr`, pass independent `astra` review, land via `mise run land`, and delete reference branch `reaction-served-early-victim-dedup` (`3115e58c`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
