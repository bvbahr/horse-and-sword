---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - 'client/battle_view.pmr defines ReactKind (None/Hit/Blocked/Checked), Reaction (kind, aim, seq: u16 wrapping 1..65535), NO_REACTION, and AgentView.react; all AgentView call sites compile with zero regressions'
  - client/served.pmr emits low-latency reactions from fight::Verdict (victim Hit/Blocked and attacker Checked) and fight::Struck (via 2-phase PendingStruck activation honoring L-WVA6SLHCGAFXVGKN), edge-triggers snapshot state.react with deterministic seen-clock deduplication (zero double-fires, zero ghost flinches on join/rejoin/stale jump/handover, dead agents emit NO_REACTION), and triggers universal attacker Checked once per real stopped blow (including strike_least == none blows) after show_stops without overriding same-frame Hit/Blocked
  - client/observer.pmr emits victim Hit/Blocked from w.react and attacker Checked from stopped blow endings (preserving Hit > Blocked > Checked priority and dead NO_REACTION) in sample_views
  - Zero core/ or content/ edits; client/served_test.pmr and client/observer_test.pmr prove every criterion above, and mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash (0x34a5b8fbf1cdd8de), and mise run save:resume all pass
---

# task/reaction-client-feeds

## Purpose
Deliver per-agent combat reaction feeds (`battle_view::Reaction` with `Hit`, `Blocked`, and `Checked`) from both networked `client/served.pmr` and direct `client/observer.pmr` so Step 3 (`task/reaction-schema-and-pose`) can drive body-reaction poses with low latency, exact aim, deterministic deduplication, and zero ghost flinches.

## Scope
In:
- `client/battle_view.pmr`: `ReactKind` (`None`, `Hit`, `Blocked`, `Checked`), `Reaction` (`kind`, `aim`, `seq: u16` wrapping `1..65535`), `NO_REACTION`, `next_react_seq`, and `AgentView.react` plus mechanical `react = battle_view::NO_REACTION` in existing `AgentView` literals.
- `client/served.pmr`: low-latency `Verdict` victim (`Hit`/`Blocked`) and attacker (`Checked`) activation, 2-phase `PendingStruck` reaction activation honoring `L-WVA6SLHCGAFXVGKN`, snapshot `state.react` edge-triggering with deterministic `seen`-clock dedup (no double-fires, no ghost flinches on join/rejoin/stale jump/handover, dead emits `NO_REACTION`), and post-`show_stops` universal attacker `Checked` detection (including `strike_least == none` blows, `stop.held_s == none`, `Hit > Blocked > Checked` priority).
- `client/observer.pmr`: direct `w.react` (`Hit`/`Blocked`) and stopped-blow attacker `Checked` emission in `sample_views` with `Hit > Blocked > Checked` priority and dead `NO_REACTION`.
- `client/served_test.pmr` and `client/observer_test.pmr` proof tests covering every criterion.

Out:
- `core/` and `content/` changes (wire/sim/save already landed in Step 1 `U-EKUJPCSVRLTIAPEZ`, `9d03ca3f`).
- `content/render/reactions.json`, `client/reactions.pmr`, `client/pose.pmr` kinematics, 1P camera kick, and flash retirement (Steps 3–5).

## Context & constraints
- Step 1 (`U-EKUJPCSVRLTIAPEZ`, `9d03ca3f`) provides `world.react`, 6-bit snapshot codec (`agent_code::REACT_*`), `fight::Verdict.victim`, and packed `fight::Struck.aim`.
- `served::take()` runs `receive()`/`heed()` before updating `served.seen = view.now_s() * tick_hz`, so both `Verdict` and `Struck` reaction activation MUST use 2-phase intake/activation after `view.now_s()` (`L-WVA6SLHCGAFXVGKN`, `L-K4ORGQRDSNXFN6FV`).
- `served::show_stops()` runs after `place()`, so universal attacker `Checked` detection runs after `show_stops()` and checks `stop.held_s == none` and `fight.wound >= stop.at`.
- Bounds-check untrusted `fight::Down` agent/aim indices (`L-I6L7KUHTO5SBYI4E`) and wrap `u16` `seq` explicitly `1..65535` (`L-TVAMIPS675BW72RQ`).
- Design reference: `/scratch/agent1/horse-and-sword/scratch/s-body-reactions-plan/REPORT.md` (§1.3–§1.4, §5.2).

## Next
Commit `STATE.md` + `PLAN.md`, push to `origin/main`, create worktree `/scratch/agent1/horse-and-sword/reaction-client-feeds` bound to `U-SJPNU3FFZCIYED74`, and launch Slot 1 coder (`neon-xhigh`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
