---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/react_tables.pmr implements preallocated, zero-post-init-allocation, bounded per-victim correlation tables (EarlyReact forward tokens with coalescing and retirement at J <= told_at, live-window SettledTick with Hit > Blocked dominance and full (victim, judge_tick, is_hit, aim) retransmit idempotence without contiguous eviction floors, PendingBlocked hold/release/resolve/discard/prune storage, and early_matches_state) with exact per-victim active counters and O(1) zero-scan no-op pruning/clearing for inactive and dead victims
  - client/react_tables_test.pmr proves every table invariant in isolation (per-victim counter parity across insertions/retirements/pruning/cross-victim eviction, zero global scans on inactive/dead victim cleanup and retirement, forward coalescing and exact early_matches_state coverage, >4 live-window settled ticks without eviction-floor artifacts, same-tick Hit > Blocked dominance and retransmit idempotence for distinct vs duplicate aims, and PendingBlocked hold/release-before/resolve-on-bind/slot-prune); zero edits to core/, content/, or client/served.pmr; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-corr-tables

## Purpose
Extract and exhaustively verify the preallocated, bounded-memory per-victim correlation tables (`client/react_tables.pmr` + `client/react_tables_test.pmr`) that back victim reaction correlation with exact per-victim active counters, O(1) dead/inactive zero-scan cleanup, live-window settled-tick dominance/idempotence, and pending-blocked hold/release storage.

## Scope
In: `client/react_tables.pmr` and `client/react_tables_test.pmr` only.
Out: `core/`, `content/`, `client/react_corr.pmr` (snapshot-interval correlation & visible-track state machine lives in sibling `U-MH3GTHCKXZS7C66M` `task/reaction-correlator`), `client/served.pmr`, and `client/served_test.pmr` (wiring lives in sibling `U-6RB2WN5N4HL76TDF` `task/reaction-served-early-wiring`).

## Context & constraints
- Clean architectural split following `astra` Verification Pass 1 on monolithic `reaction-correlator` (`2df73c26`, preserved read-only on branch `reaction-correlator` until `U-MH3GTHCKXZS7C66M` lands), which verified H1 (forward-covered refutation), H2 (handover binding invalidation), M1 (live-window retransmit idempotence), and L1 (exhaustive interleaving matrix) all resolved while flagging one Medium regression in the visible-track stale-gap reset layer (`clear_visible_react` clearing post-gap forward reactions).
- Separating bounded table storage & counter invariants (`client/react_tables.pmr`, ~550 lines) from the snapshot-interval correlation and visible-track presentation state machine (`client/react_corr.pmr`, ~550 lines) eliminates the 1,343-line monolith and makes both layers independently testable and verifiable.
- Preallocated bounded tables only (zero post-init heap allocation on hot correlation paths; `early_reacts` cap `EARLY_REACTS_MOST = 256`, `pending_blocked` cap `PENDING_BLOCKED_MOST = 256`, `settled_ticks` cap `settled_ticks_cap(tick_hz)`).

## Next
Finalized and merged onto `main` (`55632c68`); closing unit.

## Evidence
- Commit `e95f002f` merged onto `origin/main` as `55632c68` (`client/react_tables.pmr` 753 lines + `client/react_tables_test.pmr` 790 lines; zero edits to `core/`, `content/`, `client/served.pmr`, or `client/react_corr.pmr`).
- Independent `astra` Round 1 review (`%286`, `openai-codex/gpt-6.3-astra`): `VERDICT: APPROVE` (`0 High`, `0 Medium`, `2 Low` test-strength nits harvested to `B-3V5RTYB2P57CWHWZ`).
- Targeted tests (`--deny-warnings`): `client/react_tables_test.pmr` `6/6` (256-byte `early_matches_state`, forward coalescing/dominance/eviction, retirement under saturation, >4 live-window `settled_ticks` without eviction floors, `pending_blocked` ascending-tick FIFO & age expiry, 22,000 inactive calls with `0` global scans), `client/served_test.pmr` `29/29`.
- Full gates on clean `e95f002f`: `mise run check` PASS (`461` core, `310` client, `2` server, `104` dev, smoke `24/24`), cross-OS `pomar check . --deny-warnings --os {linux,macos,windows}` PASS, `pomar fmt --check`, `toolchain/check-line-starts.sh`, `reuse lint --lines`, `dp check` (`ok (1 root)`), `mise run net:hash` bit-identical 1t/4t (`0x34a5b8fbf1cdd8de`), `mise run save:resume` `4/4` PASS.

## Harvest
- [x] learning: `L-FQOMN7HYUGOKRLS5` (private per-victim active counters on bounded correlation tables guarantee O(1) inactive no-ops)
- [x] backlog: `B-3V5RTYB2P57CWHWZ` (grouped `astra` Round 1 Low test nits in `client/react_tables_test.pmr`)
