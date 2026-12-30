---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr emits low-latency victim Hit/Blocked from fight::Verdict and 2-phase PendingStruck (selecting reaction winners before flash-eclipse pruning to preserve Hit > Blocked across ticks) and correlates them bidirectionally against snapshot state.react via bounded landing-ordered multi-entry tables in both directions so interleaved multi-impact arrivals (both snapshot-first and early-first), overwritten early impacts, missing echoes, and pre-landing snapshots emit exact sequence counts with zero double-fires and zero swallowed hits
  - client/served.pmr tracks strictly monotonic attacker checked_land watermarks across activate_verdict_reacts, detect_checked (post-show_stops universal Checked including strike_least == none blows), death, and mark_handover (flooring at handover_tick - 1), and suppresses ghost flinches on fresh join, stale jump, handover, and death (dead agents emit NO_REACTION)
  - client/served_test.pmr proves every criterion above including multi-impact interleaved H1 (snapshot Hit -> snapshot Blocked -> delayed Verdict Hit) and N1 (two overlapping early impacts -> sequential delayed snapshot echoes) regressions, end-to-end loopback served::take() + stops::show() Checked proofs, and handover/reordered-verdict monotonicity; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-feeds

## Purpose
Wire low-latency networked combat reaction feeds in client/served.pmr using a bounded landing-ordered bidirectional Verdict/Struck-vs-snapshot correlation table, monotonic Checked landing watermarks, pre-eclipse Struck priority, and end-to-end served::take() proofs.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: `client/battle_view.pmr` and `client/observer.pmr` (land first in `U-SJPNU3FFZCIYED74` `task/reaction-view-and-observer`); `core/` and `content/`; Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Architectural follow-up split from `task/reaction-client-feeds` after `astra` Verification Pass 1 confirmed `H2`, `H3`, `M1`, `M2`, `M3`, `M4` resolved and surfaced multi-impact interleaved arrival bugs (`H1` + `N1`) from using single-slot `early_react`/`snap_react` fields on `Motion`.
- Replace single-slot `Motion` dedup fields with bounded landing-ordered multi-entry correlation tables in BOTH directions (`early_react` and `snap_react`) so intervening snapshot impacts or overlapping early impacts never overwrite pending unmatched tokens within `EARLY_REACT_DEDUP_S`.
- Keep strictly monotonic `checked_land` across `activate_verdict_reacts`, `detect_checked`, death, and `mark_handover` (`max(checked_land, handover_tick - 1)`), pre-eclipse `activate_struck` reaction winner selection, and honest `show_stops` production contract documentation + end-to-end `served::take()` tests.
- Reference implementation on local branch `reaction-client-feeds` (`81bd1ff4`); depends on `U-SJPNU3FFZCIYED74` (`task/reaction-view-and-observer`) landing on `main` first.


## Next
Queued behind `U-SJPNU3FFZCIYED74` (`task/reaction-view-and-observer`): branch off `main` once `U-SJPNU3FFZCIYED74` lands and implement `client/served.pmr` + `client/served_test.pmr` with bounded landing-ordered bidirectional correlation tables.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
