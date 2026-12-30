---
phase: finalize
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
Finalize and close after landing `2b325b83` on `origin/main`.

## Evidence
- Landed on `origin/main` as `2b325b83` (commits `88b3ee6d` Round 1, `d2d26b96` Fix Round 1, merged with `origin/main` `53f06dba` at `12272a8e`), strictly modifying `client/served.pmr` and `client/served_test.pmr` (zero `core/` or `content/` edits; zero `early_reacts`/`snap_hist`/early-victim code).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) review: Round 1 (`0H/1M/1L`) resolved in `d2d26b96` (monotonic `Motion.react_told_at` high-water tick + isolated loopback `activate_verdict_checked()` proof); Verification Pass 1 returned `APPROVE` (`0H/0M/0L`, both findings RESOLVED, 0 new findings).
- Verified gates on clean Fix Round 1 HEAD (`d2d26b96`) and post-merge clang-default HEAD (`12272a8e`): `served_test` 29/29, `mise run check` 868+37 passed (0 failed), cross-OS `pomar check --deny-warnings` (`linux`/`macos`/`windows`), `fmt`, `check-line-starts`, `reuse lint --lines`, `dp check` (`ok`), bit-identical `net:hash` 1t==4t `0x34a5b8fbf1cdd8de`, and `save:resume` 4/4 passed.

## Harvest
- [x] learning: `L-JZTBGW2GDRGKU3GN` — gate snapshot edge detectors on a monotonic high-water tick (`Motion.react_told_at`) rather than frame `told_at` so reordered after-only-to-interpolated snapshots never regress latched state or ghost-replay edges.
