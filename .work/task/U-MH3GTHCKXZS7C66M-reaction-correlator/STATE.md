---
phase: finalize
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
Finalizing and closing `U-MH3GTHCKXZS7C66M` (`f96436ff` landed on `origin/main`); sibling `U-6RB2WN5N4HL76TDF` (`task/reaction-served-early-wiring`) is now unblocked.

## Evidence
- Landed on `origin/main` at `f96436ff` (`Merge reaction-correlator-sm`; commits `29e62d20` + `ea3220dd` + `5c9ddb68`), strict 2-file boundary (`client/react_corr.pmr` 896 lines + `client/react_corr_test.pmr` 2,640 lines, zero edits to `client/react_tables.pmr`, `core/`, `content/`, or `client/served.pmr`).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) Verification Pass 1 returned **`VERDICT: APPROVE`** (`0 High, 0 Medium, 0 Low`; all 3 Round 1 findings resolved cleanly).
- Stamped proofs & merged gates on `ea3220dd` / `5c9ddb68`: `client/react_corr_test.pmr` **11/11 PASS**, `client/react_tables_test.pmr` **6/6 PASS**, `client/served_test.pmr` **29/29 PASS**; `mise run check` **899/899 PASS**, path-first cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings` PASS, `pomar fmt --check .` PASS, `toolchain/check-line-starts.sh` PASS, `reuse lint --lines` PASS, `dp check` PASS, `mise run net:hash` bit-identical `0x34a5b8fbf1cdd8de`, `mise run save:resume` **4/4 PASS**.

## Harvest
- [x] learning: Refutable reaction slots and visible tick provenance across wraps and fences → `L-3YZ7GD4FZZXXEIFM`
- [x] learning: Pomar 0.2.0 check and test require target path before flags → `L-PH7W7YTRVO6ZH7UF`
