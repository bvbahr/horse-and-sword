---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr decodes authoritative snapshot state.react (kind, aim, 2-bit gen) into battle_view::Reaction on non-zero edges and suppresses ghost flinches on fresh join, stale jump, handover, and death (dead agents emit NO_REACTION)
  - client/served.pmr tracks strictly monotonic attacker checked_land watermarks across Verdict.Blocked attacker Checked, post-show_stops detect_checked (universal attacker Checked including strike_least == none blows), death, and mark_handover (flooring at handover_tick - 1), keeping single-frame reaction priority (Hit > Blocked > Checked) clean without double-firing
  - client/served_test.pmr proves every criterion above including snapshot state.react edge emission, fresh join/stale/handover/death silence, Verdict.Blocked & post-show_stops universal attacker Checked, strictly monotonic checked_land across handover/reordered verdicts/death, and end-to-end loopback served::take() + stops::show() proofs; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-snapshot-and-checked

## Purpose
Wire authoritative snapshot `state.react` reaction edges and universal attacker `Checked` feeds with strictly monotonic `checked_land` watermarks in `client/served.pmr`, with end-to-end loopback `served::take()` proofs.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: low-latency victim `Verdict`/`Struck` early activation and bidirectional early-vs-snapshot correlation tables (split cleanly into sibling `U-2KQYPHRPMFYVIP6X` `task/reaction-served-early-victim-dedup`); `core/` and `content/`; Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Clean architectural split from `task/reaction-served-feeds` under `Reviews end` after `astra` Verification Pass 1 (`10859e91`) reported zero findings in snapshot `state.react` edge feeding, attacker `Checked` (`detect_checked` + `Verdict.Blocked` + monotonic `checked_land`), handover/join/stale/death silence, and loopback `served::take()` proofs, while leaving two High findings solely in the early-victim correlation table (`early_reacts`).
- Preserved local reference branch `reaction-served-feeds` (`10859e91`) holds the reviewed snapshot-edge + attacker-`Checked` implementation and tests to extract cleanly without `early_reacts`, `snap_hist`, or early victim `Verdict`/`Struck` activation.
- Landing this task immediately unblocks Step 3 (`task/reaction-schema-and-pose`) while sibling `U-2KQYPHRPMFYVIP6X` layers on the sound judgement-window low-latency victim feed independently.


## Next
Extract snapshot `state.react` edge feeding, universal attacker `Checked`, monotonic `checked_land`, and loopback `served::take()` tests into worktree `/scratch/agent1/horse-and-sword/reaction-served-snapshot-and-checked`, run independent `astra` review, and land via `mise run land`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
