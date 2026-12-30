---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - 'client/battle_view.pmr defines ReactKind (None/Hit/Blocked/Checked), Reaction (kind, aim, seq: u16 wrapping 1..65535), NO_REACTION, next_react_seq, react_rank (Hit > Blocked > Checked), and AgentView.react; all existing AgentView call sites (including served.pmr default NO_REACTION and test suites) compile with zero regressions'
  - client/observer.pmr emits victim Hit/Blocked from w.react and attacker Checked from stopped blow endings in sample_views, preserving Hit > Blocked > Checked priority across multi-tick rendered frames (begin_frame-scoped react_frame_rank), latching outranked impacts without re-firing on subsequent quiet frames, and emitting NO_REACTION for dead agents (while still recording Hit/Blocked for unkillable agents)
  - Zero core/ or content/ edits; client/observer_test.pmr (plus battle_view reaction sequence/rank unit test) proves every criterion above, and mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash (0x34a5b8fbf1cdd8de), and mise run save:resume all pass
---

# task/reaction-view-and-observer

## Purpose
Add the `battle_view::Reaction` contract (`Hit`, `Blocked`, `Checked`, wrapping `u16` `seq`, `Hit > Blocked > Checked` rank) across `AgentView` and wire direct in-process combat reaction feeds with rendered-frame-scoped priority in `client/observer.pmr`.

## Scope
In:
- `client/battle_view.pmr`: `ReactKind`, `Reaction`, `NO_REACTION`, `next_react_seq`, `react_rank`, `AgentView.react`.
- Mechanical `react = battle_view::NO_REACTION` updates across existing `AgentView` literals (`client/{served,stub,blood_test,camera_test,pose_test,scenario_test,stops_test,tier_hold_test}.pmr` + `scenario_test.pmr` arena sizing if needed).
- `client/observer.pmr` and `client/observer_test.pmr`: direct `w.react` (`Hit`/`Blocked`) and stopped-blow attacker `Checked` emission with `begin_frame()`-scoped `react_frame_rank` priority, dead `NO_REACTION`, unkillable coverage, and sequence/rank unit tests.

Out:
- Networked `client/served.pmr` reaction feeds and bidirectional `Verdict`/`Struck`/snapshot correlation tables (split cleanly into sibling `U-3PC7TV7FEJ2TCYK6` `task/reaction-served-feeds`).
- `core/` and `content/` changes; Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Split from `task/reaction-client-feeds` under `Reviews end` after `astra` Verification Pass 1 confirmed zero findings in `battle_view.pmr`, `observer.pmr`, `observer_test.pmr`, and mechanical `AgentView` sites while identifying multi-impact interleaved correlation defects solely in `client/served.pmr`.
- Read-only reference commits on local branch `reaction-client-feeds` (`a64e7ffe` + `81bd1ff4`).
- Wrap `u16` `seq` explicitly `1..65535` (`L-TVAMIPS675BW72RQ`).

## Next


## Evidence
- Added `ReactKind`, `Reaction`, `NO_REACTION`, wrapping `next_react_seq` (`1..65535`), `react_rank` (`Hit > Blocked > Checked > None`), and `AgentView.react` in `client/battle_view.pmr`, updated all mechanical `AgentView` sites across `client/`, and wired direct in-process `Hit`/`Blocked`/`Checked` reaction feeds with `begin_frame()`-scoped `react_frame_rank` precedence and unconditional `last_react` latching in `client/observer.pmr` + `client/observer_test.pmr` across commits `34b087a7` + `69082e94`, merged `--no-ff` into `main` at `60aacea2`.
- Independent `astra` review (`horse-and-sword.reaction-view-and-observer-review`): Round 1 found zero production defects and 1 Medium test-assertion gap in `client/observer_test.pmr` (`Subtest H` unkillable `Blocked` delivery + `Subtest H2` confirmed blocked impact before suppression); Fix Round 1 (`69082e94`) resolved it cleanly and Verification Pass 1 returned **`APPROVE` (0H/0M/0L)**.
- Proofs & gates on `69082e94` → `60aacea2`: `observer_test` 5/5, `pose_test` 33/33, `mise run check:quick` PASS, `dp check` PASS, `reuse lint` PASS, cross-OS `pomar check client --deny-warnings` (`linux`/`macos`/`windows`) PASS, `mise run check` PASS, bit-identical `mise run net:hash` (`0x34a5b8fbf1cdd8de` 1t==4t), `mise run save:resume` 4/4 PASS, zero `core/` or `content/` edits.

## Harvest
- [x] learning: Scope observer reaction priority to `begin_frame` rather than `step_tick` and latch outranked impacts (`L-ZDZTMUC6BRM7WLKR`)
