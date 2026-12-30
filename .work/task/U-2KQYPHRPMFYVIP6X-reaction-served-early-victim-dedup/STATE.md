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
- `U-3PC7TV7FEJ2TCYK6` (`task/reaction-served-snapshot-and-checked`) landed on `main` at `2b325b83` (with monotonic `Motion.react_told_at`, `L-JZTBGW2GDRGKU3GN`); reference branch `reaction-served-feeds` (`10859e91`) is preserved read-only until this task lands.
- Verified host judgement-window invariant from `core/net/fight.pmr` (`judge_blows`, `judge_strikes`, `down_for`, `hold_news`):
  - Every `Verdict` (`judge_blows`) is judged at `J in [land, min(first_down_tick, land + rewind_ticks)]` (`rewind_ticks = (net.melee.rewind_ms * tick_hz + 999) / 1000`).
  - Every `Struck` (`judge_blows` PvP or `judge_strikes` AI) is judged at `J in [land, min(first_down_tick, land + max(rewind_ticks, hold_ticks))]` (`hold_ticks = (net.melee.hold_ms * tick_hz + 999) / 1000`).
  - `Down.tick` is `>= J` on first delivery and retransmissions only increase `Down.tick` (`hold_news` only extends retransmission TTL), so clamping `judge_hi = clamp(down.tick, land, land + slack)` yields a sound upper bound immune to retransmission inflation.
  - Because `sim::land` writes `w.react` on tick `J`, any early token with `judge_hi <= told_at` is provably already reflected in or before snapshot `told_at` and must retire deterministically at `told_at` (even when `state_react == last_react` after a 3-impact gen wrap, or across a handover crossing), while straddling tokens (`judge_lo <= told_at < judge_hi`) survive when unmatched and carry forward.
  - Conversely, every snapshot edge observed on advancing `(prev_react_told_at, told_at]` proves its host judgement tick `J` lay in `(prev_react_told_at, told_at]`, so reverse-direction `snap_hist` matching checks interval overlap (`snap.at >= judge_lo` and `snap.prev_at < judge_hi`).


## Next
Create worktree `/scratch/agent1/horse-and-sword/reaction-served-early-victim-dedup` off `origin/main`, bind `U-2KQYPHRPMFYVIP6X`, implement the sound `[judge_lo, judge_hi]` bidirectional correlation table + low-latency victim `Verdict`/`Struck` activation in `client/{served,served_test}.pmr`, pass independent `astra` review, and land via `mise run land`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
