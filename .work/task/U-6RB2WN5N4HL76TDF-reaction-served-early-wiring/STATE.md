---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - client/served.pmr wires client/react_corr.pmr for low-latency victim Hit/Blocked activation from fight::Verdict and 2-phase PendingStruck (pre-eclipse winner selection with last-write-wins equal-rank Struck coalescing), shares ReactBuffers.make(allocator, tick_hz) across Served.join() and Served.for_test_with(), and clears per-victim correlation state only on alive-to-dead transitions (zero per-frame corpse scans)
  - client/served_test.pmr proves end-to-end loopback Served.join() UDP playback, handover post-fence jump + delayed judgement, 3-identical-impact and mixed-fate mod-3 wraps, lethal react_gen == 0 non-arming, and dead-agent O(1) stability; zero core/ or content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), and save:resume all pass
---

# task/reaction-served-early-wiring

## Purpose
Wire the standalone `client/react_corr.pmr` reaction correlator into `client/served.pmr` (`fight::Verdict`, 2-phase `PendingStruck`, shared `ReactBuffers.make`, alive-to-dead transition cleanup, handover/stale fencing) and prove end-to-end loopback UDP `Served.join()` playback in `client/served_test.pmr`.

## Scope
In: `client/served.pmr` and `client/served_test.pmr` only.
Out: `core/`, `content/`, `client/react_tables.pmr`, `client/react_corr.pmr` (landed first in prerequisites `U-2KQYPHRPMFYVIP6X` `task/reaction-corr-tables` and `U-MH3GTHCKXZS7C66M` `task/reaction-correlator`), Steps 3–5 pose kinematics, 1P kick, and flash retirement.

## Context & constraints
- Final wiring step of Step 2b-iii under `U-6SKE3CVEM5GY7IKZ` (`slice/s-body-reactions`), queued immediately after `U-MH3GTHCKXZS7C66M` (`task/reaction-correlator`) lands on `main`.
- Read-only reference branch `reaction-served-early-victim-dedup-v2` (`4f65291f`) holds the prior monolithic wiring & loopback tests (`L-WVA6SLHCGAFXVGKN` 2-phase `PendingStruck`, pre-eclipse reaction winner selection, last-write-wins equal-rank `Struck` coalescing, shared `ReactBuffers.make(allocator, tick_hz)`, and `Served.join()` loopback harness); delete both read-only reference branches (`reaction-served-early-victim-dedup` `3115e58c` and `reaction-served-early-victim-dedup-v2` `4f65291f`) once this task lands.
- Must call `react_corr` death cleanup ONLY on alive-to-dead transitions (`was_standing and not now_standing`, never scanning dead corpses every frame).

## Next
Ready to close: landed on `origin/main` as `1227db26` after independent `astra` Round 1 (`0H/2M/0L`) → Fix Round 1 (`ab8cd19c`) → VP1 `APPROVE` (`0H/0M/0L`) and full pre-land gates.

## Evidence
- **Landed commit:** `1227db26` on `origin/main` (merge of `8b3599bf` / `ab8cd19c`, strict 2-file boundary: `client/served.pmr` and `client/served_test.pmr`; zero `core/` or `content/` edits).
- **Independent review (`astra`, `openai-codex/gpt-6.3-astra`):** Round 1 (`0H/2M/0L` — `activate_struck` delayed-judgement prune clock and pre-`place` `activate_verdict_checked` rejoin gap) → Fix Round 1 (`ab8cd19c`) → VP1 **`VERDICT: APPROVE` (`0 High, 0 Medium, 0 Low`)**.
- **Tests & proofs (`pre-land.log`, `proofs-fix1.log`, `gates-fix1.log`):**
  - `client/served_test.pmr`: `39 passed, 0 failed` (end-to-end loopback `Served.join()` UDP playback, handover post-fence jump + delayed judgement, 3-identical-impact & mixed-fate mod-3 wraps, lethal `react_gen == 0` non-arming, dead-agent O(1) stability, delayed-judgement `PendingStruck` retention, post-rejoin `Checked` preservation).
  - `client/react_corr_test.pmr`: `11 passed, 0 failed`; `client/react_tables_test.pmr`: `6 passed, 0 failed`.
  - `mise run check` on merged commit `8b3599bf`: **PASS** (`net:hash` bit-identical `0x34a5b8fbf1cdd8de`; `save:resume` 4/4).
  - Cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings --time`: `334 / 334 / 331` modules, 0 warnings.
  - `pomar fmt . --check`, `toolchain/check-line-starts.sh`, `reuse lint --lines`, `dp check`: all PASS (`ok (1 root)`).

## Harvest
- [x] learning: Split-clock `PendingStruck` expiry/eviction, post-`place()` `activate_verdict_checked` + rejoin `answered()` anchoring/fencing, delayed takeover `owned_since` propagation, and `view_with_prev` alive-to-dead transition ordering (`L-3YT5XD6XZHHKUFOZ`).
